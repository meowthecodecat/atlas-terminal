from __future__ import annotations

from backend.app.ml.sentiment import SentimentScorer


def test_sentiment_scorer_with_stub_analyzer():
    def fake_analyzer(text: str, truncation: bool = True):
        assert truncation is True
        return [{"label": "positive", "score": 0.9}]

    scorer = SentimentScorer(analyzer=fake_analyzer)
    result = scorer.score("Atlas is exceptional.")
    assert result["label"] == "positive"
    assert abs(result["score"] - 0.9) < 1e-6

