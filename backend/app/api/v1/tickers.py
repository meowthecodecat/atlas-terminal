"""
Ticker analytics endpoints placeholder.
"""

from __future__ import annotations

from statistics import mean
from typing import Annotated, Dict

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from pydantic import BaseModel, Field
from sqlmodel import Session, select

from ...db.session import get_session
from ...models.news import NewsArticle
from ...services import PriceSnapshotService

router = APIRouter(prefix="/tickers")


class TickerEffectsResponse(BaseModel):
    ticker: str = Field(max_length=8)
    window: str
    articles: int
    average_sentiment: float
    sentiment_breakdown: Dict[str, int]
    price_change_pct: float
    last_close: float


@router.get(
    "/{ticker}/effects",
    summary="Ticker effects windowed statistics",
    response_model=TickerEffectsResponse,
)
async def read_ticker_effects(
    ticker: Annotated[str, Path(max_length=8)],
    window: Annotated[str, Query(regex="^(1h|1d)$")] = "1d",
    session: Session = Depends(get_session),
) -> TickerEffectsResponse:
    assert ticker
    assert window in {"1h", "1d"}
    articles = session.exec(select(NewsArticle)).all()
    relevant = [
        article
        for article in articles
        if ticker.upper() in {item.upper() for item in article.tickers}
    ]
    breakdown: Dict[str, int] = {"positive": 0, "neutral": 0, "negative": 0}
    scores = []
    for article in relevant:
        label = article.sentiment_label.lower()
        breakdown[label] = breakdown.get(label, 0) + 1
        scores.append(article.sentiment_score)
    avg_sentiment = float(mean(scores)) if scores else 0.0
    price_service = PriceSnapshotService(window_minutes=60 if window == "1h" else 1440)
    snapshot = await price_service.fetch_window(ticker)

    return TickerEffectsResponse(
        ticker=ticker.upper(),
        window=window,
        articles=len(relevant),
        average_sentiment=avg_sentiment,
        sentiment_breakdown=breakdown,
        price_change_pct=snapshot.get("change_pct", 0.0),
        last_close=snapshot.get("close", 0.0),
    )
