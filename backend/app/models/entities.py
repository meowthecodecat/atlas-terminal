"""
Entity alias persistence models.
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import UniqueConstraint
from sqlmodel import Field

from .base import AtlasModel


class EntityAlias(AtlasModel, table=True):
    """Alias mapping to canonical tickers."""

    __tablename__ = "entity_aliases"
    __table_args__ = (UniqueConstraint("alias", name="uq_entity_alias"),)

    id: Optional[int] = Field(default=None, primary_key=True)
    alias: str = Field(nullable=False, max_length=256, index=True)
    ticker: str = Field(nullable=False, max_length=12, index=True)
    score: float = Field(default=1.0)

