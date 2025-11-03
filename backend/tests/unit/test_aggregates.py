from __future__ import annotations

from backend.app.services.aggregates import MarketSentimentService


def test_market_sentiment_compute_and_breadth():
    service = MarketSentimentService()
    result = service.compute([0.5, -0.1, 0.3])
    assert result["sentiment_label"] == "positive"
    assert 0.0 <= result["sentiment_score"] <= 1.0

    breadth = service.classify_market_breadth(
        [
            {"ticker": "AAPL", "change_pct": 1.2},
            {"ticker": "MSFT", "change_pct": -0.6},
            {"ticker": "GOOGL", "change_pct": 0.0},
        ]
    )
    assert breadth["advancers"] == 1
    assert breadth["decliners"] == 1
    assert breadth["neutral"] == 1
