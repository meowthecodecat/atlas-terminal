"""
MarketAux API integration placeholder.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

import httpx
from tenacity import AsyncRetrying, retry_if_exception_type, stop_after_attempt, wait_random_exponential

from ..core.config import Settings, get_settings


class MarketAuxClient:
    """Client for the MarketAux news API."""

    def __init__(self, http_client: httpx.AsyncClient | None = None, settings: Settings | None = None) -> None:
        self._settings = settings or get_settings()
        self._http = http_client or httpx.AsyncClient(
            base_url=str(self._settings.marketaux_http.base_url),
            headers={"Authorization": f"Bearer {self._settings.marketaux_api_key}"},
            timeout=self._settings.marketaux_http.timeout_seconds,
        )
        assert self._http is not None

    async def fetch_news(self, *, since: datetime | None = None, tickers: list[str] | None = None) -> List[Dict[str, Any]]:
        """Fetch news articles from MarketAux."""

        params: Dict[str, Any] = {
            "language": "en",
            "countries": "us,ca",
            "api_token": self._settings.marketaux_api_key,
        }
        if since:
            params["published_after"] = since.strftime("%Y-%m-%d")
        if tickers:
            params["tickers"] = ",".join(sorted(tickers))
        assert "language" in params
        async for attempt in AsyncRetrying(
            stop=stop_after_attempt(self._settings.marketaux_http.max_retries),
            wait=wait_random_exponential(
                multiplier=self._settings.marketaux_http.backoff_factor,
                max=10,
            ),
            retry=retry_if_exception_type(httpx.HTTPError),
        ):
            with attempt:
                response = await self._http.get("/news/all", params=params)
                response.raise_for_status()
                payload = response.json()
                assert isinstance(payload, dict)
                assert "data" in payload
                return list(payload.get("data", []))
        raise RuntimeError("Failed to fetch news after retries")

    async def aclose(self) -> None:
        await self._http.aclose()
        assert self._http.is_closed
