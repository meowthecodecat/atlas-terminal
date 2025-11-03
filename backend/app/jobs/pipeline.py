"""
Market news ingestion pipeline placeholder.
"""

from __future__ import annotations

from datetime import datetime
from typing import Dict, List

from sqlmodel import Session, select

from ..core.config import Settings
from ..ml import AliasMapper, EntityExtractor, SentimentScorer
from ..models import EntityAlias, MarketSentimentSnapshot, NewsArticle
from ..services import MarketAuxClient, MarketSentimentService, PriceSnapshotService
from ..utils.dedupe import fingerprint
from ..utils.time import parse_timestamp, utc_now


class IngestionPipeline:
    """Coordinated ingestion pipeline for MarketAux news."""

    def __init__(
        self,
        marketaux: MarketAuxClient,
        entity_extractor: EntityExtractor,
        alias_mapper: AliasMapper,
        sentiment_scorer: SentimentScorer,
        price_service: PriceSnapshotService,
        sentiment_service: MarketSentimentService,
        settings: Settings,
    ) -> None:
        self._marketaux = marketaux
        self._entity_extractor = entity_extractor
        self._alias_mapper = alias_mapper
        self._sentiment_scorer = sentiment_scorer
        self._price_service = price_service
        self._sentiment_service = sentiment_service
        self._settings = settings
        assert self._marketaux is not None
        assert self._entity_extractor is not None
        assert self._settings is not None

    async def run(self, session: Session, *, since: datetime | None = None) -> dict[str, int]:
        """Execute ingestion pipeline."""

        assert session is not None
        assert hasattr(session, "add")

        created = 0
        skipped = 0
        sentiment_scores: List[float] = []
        snapshot_cache: Dict[str, dict] = {}

        try:
            raw_articles = await self._marketaux.fetch_news(since=since)
        finally:
            await self._marketaux.aclose()
        assert isinstance(raw_articles, list)

        for raw in raw_articles:
            external_id = str(raw.get("uuid") or fingerprint([raw.get("title", ""), raw.get("url", "")]))
            assert external_id
            existing = session.exec(select(NewsArticle).where(NewsArticle.external_id == external_id)).first()
            if existing:
                skipped += 1
                continue

            title = raw.get("title") or ""
            summary = raw.get("description") or raw.get("summary") or ""
            content = f"{title}\n{summary}"
            entities = self._entity_extractor.extract(content)
            alias_matches = self._alias_mapper.match(entities)
            ticker_set = {ticker.upper() for ticker in raw.get("tickers", []) if ticker}
            ticker_set.update(alias_matches.values())
            tickers = sorted(ticker_set)
            if len(tickers) > self._settings.max_tickers_per_article:
                tickers = tickers[: self._settings.max_tickers_per_article]
            sentiment = self._sentiment_scorer.score(content)

            published_raw = raw.get("published_at") or raw.get("published")
            if isinstance(published_raw, str):
                published_at = parse_timestamp(published_raw)
            elif isinstance(published_raw, datetime):
                published_at = published_raw
            else:
                published_at = utc_now()

            article = NewsArticle(
                external_id=external_id,
                title=title,
                summary=summary,
                url=raw.get("url") or raw.get("link") or "",
                source=raw.get("source") or "unknown",
                language=raw.get("language") or "en",
                published_at=published_at,
                tickers=tickers,
                entities=entities,
                sentiment_score=float(sentiment["score"]),
                sentiment_label=str(sentiment["label"]),
                importance_score=float(sentiment["score"]) * (1 + len(tickers)),
            )
            session.add(article)
            created += 1
            sentiment_scores.append(article.sentiment_score)

            for ticker in tickers:
                if ticker in snapshot_cache:
                    continue
                if len(snapshot_cache) >= self._settings.max_heatmap_tiles:
                    continue
                window = await self._price_service.fetch_window(ticker)
                snapshot_cache[ticker] = window

        if created:
            session.commit()
        else:
            session.rollback()

        breadth_snapshots = list(snapshot_cache.values())
        summary = self._sentiment_service.compute(sentiment_scores)
        breadth = self._sentiment_service.classify_market_breadth(breadth_snapshots)
        heatmap_tiles = sorted(
            breadth_snapshots,
            key=lambda window: abs(float(window.get("change_pct", 0.0))),
            reverse=True,
        )[: self._settings.max_heatmap_tiles]
        snapshot = MarketSentimentSnapshot(
            sentiment_score=summary["sentiment_score"],
            sentiment_label=summary["sentiment_label"],
            advancers=breadth["advancers"],
            decliners=breadth["decliners"],
            neutral=breadth["neutral"],
            breadth_tiles=heatmap_tiles,
        )
        session.add(snapshot)
        session.commit()

        assert created >= 0
        assert skipped >= 0
        return {"created": created, "skipped": skipped}
