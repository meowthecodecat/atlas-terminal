"""
Database session management built on SQLModel.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

from sqlalchemy import text
from sqlmodel import Session, SQLModel, create_engine

from ..core.config import Settings, get_settings


class SessionFactory:
    """Lazy SQLModel engine and session factory."""

    def __init__(self, settings: Settings | None = None) -> None:
        self._settings = settings or get_settings()
        self._engine = create_engine(
            self._settings.database_url,
            echo=False,
            pool_pre_ping=True,
            connect_args={"check_same_thread": False} if "sqlite" in self._settings.database_url else {},
        )

    @property
    def engine(self):
        return self._engine

    def create_all(self) -> None:
        """Create database tables."""

        SQLModel.metadata.create_all(self._engine)
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        """Apply lightweight, programmatic migrations."""

        if "sqlite" not in self._settings.database_url:
            return
        with Session(self._engine) as session:
            result = session.exec(text("PRAGMA table_info('market_sentiment_snapshots')")).all()
            column_names = {row[1] for row in result}
            if "breadth_tiles" not in column_names:
                session.exec(text("ALTER TABLE market_sentiment_snapshots ADD COLUMN breadth_tiles TEXT DEFAULT '[]'"))
                session.commit()

    @contextmanager
    def session(self) -> Iterator[Session]:
        """Context-managed session."""

        with Session(self._engine) as session:
            yield session

    def __call__(self) -> Iterator[Session]:
        """FastAPI dependency hook."""

        with self.session() as session:
            yield session


session_factory = SessionFactory()


def get_session() -> Iterator[Session]:
    """FastAPI dependency to yield a session."""

    yield from session_factory()
