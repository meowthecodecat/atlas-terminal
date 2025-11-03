"""
Declarative base for SQLModel models.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class AtlasModel(SQLModel):
    """Base model with common metadata fields."""

    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    def touch(self) -> None:
        """Update the modification timestamp."""

        self.updated_at = datetime.utcnow()

