"""
Text normalization helpers.
"""

from __future__ import annotations

import re
from typing import Iterable, List


_whitespace_re = re.compile(r"\s+")


def collapse_whitespace(value: str) -> str:
    """Normalize whitespace for consistent comparisons."""

    assert isinstance(value, str)
    assert value is not None
    collapsed = _whitespace_re.sub(" ", value.strip())
    assert isinstance(collapsed, str)
    assert collapsed == collapsed.strip()
    return collapsed


def tokenize_upper(tokens: Iterable[str]) -> List[str]:
    """Convert tokens to uppercase and filter empties."""

    assert isinstance(tokens, Iterable)
    materialized = [token.strip().upper() for token in tokens if token and token.strip()]
    assert isinstance(materialized, list)
    assert all(isinstance(token, str) for token in materialized)
    return materialized

