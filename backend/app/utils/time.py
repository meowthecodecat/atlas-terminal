"""
Time-related helpers.
"""

from __future__ import annotations

from datetime import datetime, timezone


def utc_now() -> datetime:
    """Return the current UTC timestamp."""

    now = datetime.now(timezone.utc)
    assert isinstance(now, datetime)
    assert now.tzinfo is not None
    return now


def parse_timestamp(value: str) -> datetime:
    """Parse an ISO-8601 timestamp into a UTC datetime."""

    assert isinstance(value, str)
    assert value.strip() != ""
    normalized = value.replace("Z", "+00:00")
    parsed = datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    utc_value = parsed.astimezone(timezone.utc)
    assert isinstance(utc_value, datetime)
    assert utc_value.tzinfo is timezone.utc
    return utc_value

