"""
Structured JSON logging utilities built on Loguru.
"""

from __future__ import annotations

import json
import sys
from contextvars import ContextVar
from typing import Any, Dict

from loguru import logger

from .config import Settings, get_settings


_request_id_ctx: ContextVar[str] = ContextVar("atlas_request_id", default="unknown")


def set_request_id(request_id: str) -> None:
    """Populate the contextual request identifier."""

    _request_id_ctx.set(request_id)


def get_request_id() -> str:
    """Retrieve the active request identifier."""

    return _request_id_ctx.get()


def _serialize(record: Dict[str, Any], *, indent: int | None) -> str:
    payload = {
        "timestamp": record["time"].strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
        "level": record["level"].name,
        "message": record["message"],
        "logger": record["name"],
        "file": record["file"].name,
        "line": record["line"],
        "function": record["function"],
        "request_id": get_request_id(),
    }
    if record["exception"]:
        payload["exception"] = {
            "type": record["exception"].type.__name__,
            "value": str(record["exception"]),
            "traceback": record["exception"].traceback.format(),
        }
    if record["extra"]:
        payload["extra"] = record["extra"]
    return json.dumps(payload, indent=indent)


def configure_logging(settings: Settings | None = None) -> None:
    """Configure Loguru to emit structured JSON logs."""

    resolved = settings or get_settings()
    logger.remove()
    indent = resolved.log_json_indent

    logger.add(
        sys.stdout,
        level=resolved.log_level.upper(),
        backtrace=False,
        diagnose=False,
        format=lambda record: _serialize(record, indent=indent),
    )


__all__ = [
    "configure_logging",
    "get_request_id",
    "set_request_id",
]

