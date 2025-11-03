from __future__ import annotations

from datetime import datetime, timezone

import pytest

from backend.app.db import session as session_module
from backend.app.models.news import NewsArticle


@pytest.mark.asyncio
async def test_news_listing_filters_and_limits(client):
    with session_module.session_factory.session() as session:
        article = NewsArticle(
            external_id="test-uuid-1",
            title="Atlas launches coverage",
            summary="Atlas terminal expands analytics.",
            url="http://example.com/article",
            source="Example",
            language="en",
            published_at=datetime.now(timezone.utc),
            tickers=["AAPL"],
            entities=["Atlas", "Apple"],
            sentiment_score=0.42,
            sentiment_label="positive",
            importance_score=0.84,
        )
        session.add(article)
        session.commit()
        session.refresh(article)
        assert article.id is not None
        assert article.sentiment_label == "positive"

    response = await client.get("/v1/news?limit=5&ticker=AAPL")
    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert "AAPL" in payload[0]["tickers"]
