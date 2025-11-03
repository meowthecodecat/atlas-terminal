"""
Versioned API routing for Atlas backend.
"""

from fastapi import APIRouter

from . import health, ingest, market, news, sentiment, tickers

api_router = APIRouter(prefix="/v1")

api_router.include_router(health.router, tags=["health"])
api_router.include_router(ingest.router, tags=["ingest"])
api_router.include_router(news.router, tags=["news"])
api_router.include_router(tickers.router, tags=["tickers"])
api_router.include_router(market.router, tags=["market"])
api_router.include_router(sentiment.router, tags=["sentiment"])

__all__ = ["api_router"]

