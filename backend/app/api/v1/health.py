"""
Health endpoint.
"""

from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel, Field

from ...core.config import get_settings
from ...utils.time import utc_now


router = APIRouter(prefix="/health")


class HealthResponse(BaseModel):
    status: str = Field(validation_alias="status")
    timestamp: datetime
    environment: str


@router.get("", response_model=HealthResponse, summary="Service health probe")
async def read_health() -> HealthResponse:
    settings = get_settings()
    now = utc_now()
    assert settings.environment in {"dev", "test", "prod"}
    assert isinstance(now, datetime)
    return HealthResponse(status="ok", timestamp=now, environment=settings.environment)
