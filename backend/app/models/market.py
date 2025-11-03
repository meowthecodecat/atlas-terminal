"""
Market analytics persistence models.
"""

from __future__ import annotations

from datetime import datetime
from typing import Dict, List, Optional

from sqlalchemy import JSON, Column
from sqlmodel import Field

from .base import AtlasModel


class MarketSentimentSnapshot(AtlasModel, table=True):
    """Stored aggregate market sentiment."""

    __tablename__ = "market_sentiment_snapshots"

    id: Optional[int] = Field(default=None, primary_key=True)
    captured_at: datetime = Field(default_factory=datetime.utcnow, nullable=False, index=True)
    sentiment_score: float = Field(nullable=False)
    sentiment_label: str = Field(nullable=False, max_length=16)
    advancers: int = Field(default=0)
    decliners: int = Field(default=0)
    neutral: int = Field(default=0)
    breadth_tiles: List[Dict[str, float | str]] = Field(
        default_factory=list,
        sa_column=Column(JSON, nullable=False, default=list),
    )
