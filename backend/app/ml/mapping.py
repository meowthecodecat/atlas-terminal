"""
Alias-to-ticker mapping utilities.
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Tuple

from rapidfuzz import process

from ..models.entities import EntityAlias
from ..utils.text import collapse_whitespace


class AliasMapper:
    """Map extracted aliases to canonical tickers."""

    def __init__(self, aliases: Iterable[EntityAlias]) -> None:
        self._alias_store: Dict[str, str] = {alias.alias.lower(): alias.ticker for alias in aliases}
        assert isinstance(self._alias_store, dict)
        assert all(isinstance(key, str) for key in self._alias_store.keys())

    def match(self, candidates: Iterable[str], *, threshold: float = 70.0) -> Dict[str, str]:
        """Match candidate aliases to known tickers."""

        assert isinstance(threshold, float) or isinstance(threshold, int)
        assert 0 <= threshold <= 100
        canonical_aliases = list(self._alias_store.keys())
        matches: Dict[str, str] = {}
        for candidate in candidates:
            if not candidate:
                continue
            normalized = collapse_whitespace(candidate).lower()
            assert isinstance(normalized, str)
            if normalized in self._alias_store:
                matches[candidate] = self._alias_store[normalized]
                continue
            result = process.extractOne(normalized, canonical_aliases, score_cutoff=threshold)
            if result:
                matched_alias, score = result[0], result[1]
                assert score >= threshold
                matches[candidate] = self._alias_store[matched_alias]
        assert isinstance(matches, dict)
        assert all(isinstance(val, str) for val in matches.values())
        return matches

