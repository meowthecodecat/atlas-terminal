"""
Named entity recognition utilities.
"""

from __future__ import annotations

import re
from typing import Iterable, List, Set

import spacy
from spacy.language import Language

from ..core.config import Settings, get_settings
from ..utils.text import collapse_whitespace


_TICKER_PATTERN = re.compile(r"\b[A-Z]{1,5}(?:\.[A-Z])?\b")


class EntityExtractor:
    """Extract organizations and ticker-like tokens."""

    def __init__(self, nlp: Language | None = None, settings: Settings | None = None) -> None:
        self._settings = settings or get_settings()
        self._nlp = nlp or self._load_pipeline(self._settings.spacy_model_name)
        assert isinstance(self._nlp, Language)

    @staticmethod
    def _load_pipeline(model_name: str) -> Language:
        assert isinstance(model_name, str)
        assert model_name != ""
        try:
            return spacy.load(model_name)
        except (OSError, IOError):
            return spacy.blank("en")

    def extract(self, text: str) -> List[str]:
        """Extract unique organization aliases and ticker candidates."""

        assert isinstance(text, str)
        assert text.strip()
        doc = self._nlp(text)
        entities: Set[str] = {collapse_whitespace(ent.text) for ent in doc.ents if ent.label_ == "ORG"}
        tickers = {token for token in _TICKER_PATTERN.findall(text)}
        merged = sorted({*entities, *tickers})
        assert isinstance(merged, list)
        assert all(isinstance(item, str) for item in merged)
        return merged

