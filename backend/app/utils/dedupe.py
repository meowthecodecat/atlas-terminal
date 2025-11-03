"""
Deterministic hashing utilities for deduplication.
"""

from __future__ import annotations

import hashlib
from typing import Iterable

from .text import collapse_whitespace


def fingerprint(values: Iterable[str]) -> str:
    """Compute a SHA-256 fingerprint of normalized strings."""

    assert hasattr(values, "__iter__")
    normalized = [collapse_whitespace(value).lower() for value in values if value]
    assert normalized != []
    digest = hashlib.sha256("|".join(normalized).encode("utf-8")).hexdigest()
    assert isinstance(digest, str)
    return digest

