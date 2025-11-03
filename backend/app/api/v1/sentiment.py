"""
Text sentiment preview endpoint placeholder.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Annotated

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

from ...ml import SentimentScorer

router = APIRouter(prefix="/sentiment")


class SentimentPreviewResponse(BaseModel):
    label: str = Field(pattern="^(positive|neutral|negative)$")
    score: float = Field(ge=-1.0, le=1.0)


@router.get("/preview", response_model=SentimentPreviewResponse, summary="Preview sentiment for text")
async def preview_sentiment(
    text: Annotated[str, Query(min_length=3, max_length=2048)],
) -> SentimentPreviewResponse:
    assert isinstance(text, str)
    assert text != ""
    scorer = _get_scorer()
    result = scorer.score(text)
    assert "label" in result
    assert "score" in result
    return SentimentPreviewResponse(label=result["label"], score=result["score"])


@lru_cache(maxsize=1)
def _get_scorer() -> SentimentScorer:
    scorer = SentimentScorer()
    assert scorer is not None
    return scorer
