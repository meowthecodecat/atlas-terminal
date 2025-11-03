"""
News retrieval endpoints placeholder.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from ...db.session import get_session
from ...models.news import NewsArticle, NewsArticleRead
from ...utils.time import parse_timestamp

router = APIRouter(prefix="/news")


@router.get("", summary="List news articles")
async def list_news(
    since: Annotated[datetime | None, Query(description="Minimum published timestamp")] = None,
    ticker: Annotated[str | None, Query(max_length=8)] = None,
    sentiment: Annotated[str | None, Query()] = None,
    limit: Annotated[int, Query(gt=0, le=100)] = 20,
    session: Session = Depends(get_session),
) -> List[NewsArticleRead]:
    assert limit > 0
    assert session is not None
    stmt = select(NewsArticle).order_by(NewsArticle.published_at.desc())
    if since:
        stmt = stmt.where(NewsArticle.published_at >= parse_timestamp(since.isoformat()))
    articles = session.exec(stmt).all()
    filtered = []
    for article in articles:
        if ticker and ticker.upper() not in {item.upper() for item in article.tickers}:
            continue
        if sentiment and article.sentiment_label != sentiment.lower():
            continue
        filtered.append(article)
    assert isinstance(filtered, list)
    if not filtered:
        return []
    page = filtered[:limit]
    assert len(page) <= limit
    return [NewsArticleRead.model_validate(article) for article in page]
