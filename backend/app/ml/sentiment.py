"""
Financial sentiment scoring with FinBERT.
"""

from __future__ import annotations

from typing import Dict, Protocol

from transformers import pipeline

from ..core.config import Settings, get_settings
from ..utils.text import collapse_whitespace


class SentimentAnalyzer(Protocol):
    def __call__(self, text: str, *, truncation: bool = True) -> list[dict]:
        ...


class SentimentScorer:
    """Sentiment scorer powered by FinBERT."""

    def __init__(self, settings: Settings | None = None, analyzer: SentimentAnalyzer | None = None) -> None:
        self._settings = settings or get_settings()
        self._pipeline = analyzer or pipeline("sentiment-analysis", model=self._settings.finbert_model_name)
        assert self._pipeline is not None

    def score(self, text: str) -> Dict[str, float | str]:
        """Return sentiment label and score for the provided text."""

        assert isinstance(text, str)
        normalized = collapse_whitespace(text)
        assert normalized
        result = self._pipeline(normalized, truncation=True)[0]
        label = result["label"].lower()
        score = float(result["score"])
        assert label in {"positive", "neutral", "negative"}
        assert 0.0 <= score <= 1.0
        return {"label": label, "score": score}
