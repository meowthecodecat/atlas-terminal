"""
Ingestion endpoints placeholder.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlmodel import Session, select

from ...core.config import get_settings
from ...db.session import get_session
from ...jobs.pipeline import IngestionPipeline
from ...ml import AliasMapper, EntityExtractor, SentimentScorer
from ...models import EntityAlias
from ...services import MarketAuxClient, MarketSentimentService, PriceSnapshotService
from ...utils.time import parse_timestamp

router = APIRouter(prefix="/ingest")


class IngestionResponse(BaseModel):
    status: Literal["completed"]
    created: int
    skipped: int


@router.post("/run", status_code=202, summary="Trigger MarketAux ingestion")
async def trigger_ingestion(
    since: Annotated[datetime | None, Query(description="ISO-8601 timestamp")],
    session: Session = Depends(get_session),
) -> IngestionResponse:
    assert session is not None
    since_dt = parse_timestamp(since.isoformat()) if since else None
    aliases = session.exec(select(EntityAlias)).all()
    settings = get_settings()
    pipeline = IngestionPipeline(
        marketaux=MarketAuxClient(settings=settings),
        entity_extractor=EntityExtractor(),
        alias_mapper=AliasMapper(aliases),
        sentiment_scorer=SentimentScorer(),
        price_service=PriceSnapshotService(timeout_seconds=settings.yfinance_timeout_seconds),
        sentiment_service=MarketSentimentService(),
        settings=settings,
    )
    result = await pipeline.run(session, since=since_dt)
    assert "created" in result
    assert "skipped" in result
    return IngestionResponse(status="completed", created=result["created"], skipped=result["skipped"])
