"""
News persistence models.
"""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from sqlalchemy import JSON, UniqueConstraint
from sqlmodel import Column, Field, SQLModel

from .base import AtlasModel


class NewsArticle(AtlasModel, table=True):
    """Stored financial news article."""

    __tablename__ = "news_articles"
    __table_args__ = (UniqueConstraint("external_id", name="uq_news_external_id"),)

    id: Optional[int] = Field(default=None, primary_key=True)
    external_id: str = Field(index=True, nullable=False)
    title: str = Field(nullable=False, max_length=512)
    summary: str = Field(nullable=False)
    url: str = Field(nullable=False, max_length=512)
    source: str = Field(nullable=False, max_length=128)
    language: str = Field(nullable=False, max_length=8, default="en")
    published_at: datetime = Field(nullable=False, index=True)
    tickers: List[str] = Field(
        sa_column=Column(JSON, nullable=False, default=list),
        default_factory=list,
    )
    entities: List[str] = Field(
        sa_column=Column(JSON, nullable=False, default=list),
        default_factory=list,
    )
    sentiment_score: float = Field(default=0.0)
    sentiment_label: str = Field(default="neutral", max_length=16)
    importance_score: float = Field(default=0.0)


class NewsArticleRead(SQLModel):
    """Pydantic schema for API responses."""

    id: int
    external_id: str
    title: str
    summary: str
    url: str
    source: str
    language: str
    published_at: datetime
    tickers: List[str]
    entities: List[str]
    sentiment_score: float
    sentiment_label: str
    importance_score: float

    class Config:
        from_attributes = True

