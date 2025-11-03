"""
Sentiment aggregation placeholder service.
"""

from __future__ import annotations

from statistics import mean
from typing import Iterable, Sequence


class MarketSentimentService:
    """Aggregate sentiment metrics."""

    def compute(self, scores: Iterable[float]) -> dict[str, float | str]:
        materialized = [float(score) for score in scores if score is not None]
        assert isinstance(materialized, list)
        assert all(isinstance(score, float) for score in materialized)
        if not materialized:
            return {"sentiment_score": 0.0, "sentiment_label": "neutral"}
        avg = float(mean(materialized))
        label = "positive" if avg > 0.2 else "negative" if avg < -0.2 else "neutral"
        assert label in {"positive", "neutral", "negative"}
        return {"sentiment_score": avg, "sentiment_label": label}

    def classify_market_breadth(self, price_windows: Sequence[dict]) -> dict[str, int]:
        """Classify price windows into advancers/decliners/neutral."""

        advancers = 0
        decliners = 0
        neutral = 0
        for window in price_windows:
            change = float(window.get("change_pct", 0.0))
            assert isinstance(change, float)
            if change > 0.25:
                advancers += 1
            elif change < -0.25:
                decliners += 1
            else:
                neutral += 1
        assert advancers + decliners + neutral == len(price_windows)
        return {"advancers": advancers, "decliners": decliners, "neutral": neutral}
