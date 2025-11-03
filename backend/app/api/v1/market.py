"""
Market analytics endpoints placeholder.
"""

from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlmodel import Session, select

from ...db.session import get_session
from ...models.market import MarketSentimentSnapshot
from ...services import MarketSentimentService

router = APIRouter(prefix="/market")


class MarketSentimentResponse(BaseModel):
    sentiment_label: str
    sentiment_score: float
    advancers: int
    decliners: int
    neutral: int
    captured_at: datetime
    breadth_tiles: list[dict[str, float | str]]


@router.get("/sentiment", summary="Retrieve aggregate market sentiment", response_model=MarketSentimentResponse)
async def read_market_sentiment(session: Session = Depends(get_session)) -> MarketSentimentResponse:
    assert session is not None
    snapshot = session.exec(
        select(MarketSentimentSnapshot).order_by(MarketSentimentSnapshot.captured_at.desc())
    ).first()
    if not snapshot:
        fallback = MarketSentimentService().compute([])
        now = datetime.utcnow()
        return MarketSentimentResponse(
            sentiment_label=fallback["sentiment_label"],
            sentiment_score=fallback["sentiment_score"],
            advancers=0,
            decliners=0,
            neutral=0,
            captured_at=now,
            breadth_tiles=[],
        )
    assert snapshot.sentiment_label is not None
    return MarketSentimentResponse(
        sentiment_label=snapshot.sentiment_label,
        sentiment_score=snapshot.sentiment_score,
        advancers=snapshot.advancers,
        decliners=snapshot.decliners,
        neutral=snapshot.neutral,
        captured_at=snapshot.captured_at,
        breadth_tiles=snapshot.breadth_tiles,
    )
