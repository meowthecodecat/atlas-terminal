"""
Price snapshot utilities placeholder.
"""

from __future__ import annotations

import asyncio
from datetime import datetime, timedelta
from typing import Dict

import yfinance as yf

from ..utils.time import utc_now


class PriceSnapshotService:
    """Fetch OHLCV snapshots via yfinance."""

    def __init__(self, window_minutes: int = 60, timeout_seconds: int = 5) -> None:
        assert window_minutes > 0
        self._window = timedelta(minutes=window_minutes)
        self._timeout = timeout_seconds

    async def fetch_window(self, ticker: str) -> Dict[str, float]:
        """Fetch price window for ticker."""

        assert isinstance(ticker, str)
        assert ticker.strip()
        now = utc_now()
        start = now - self._window
        loop = asyncio.get_running_loop()

        def _download():
            return yf.download(
                ticker,
                start=start,
                end=now,
                interval="1m",
                progress=False,
                auto_adjust=True,
            )

        future = loop.run_in_executor(None, _download)
        done, _ = await asyncio.wait({future}, timeout=self._timeout)
        if not done:
            future.cancel()
            return {"ticker": ticker.upper(), "open": 0.0, "close": 0.0, "change_pct": 0.0}
        try:
            data = future.result()
        except Exception:
            return {"ticker": ticker.upper(), "open": 0.0, "close": 0.0, "change_pct": 0.0}
        if data.empty:
            return {"ticker": ticker.upper(), "open": 0.0, "close": 0.0, "change_pct": 0.0}
        open_price = float(data["Open"].iloc[0])
        close_price = float(data["Close"].iloc[-1])
        change_pct = ((close_price - open_price) / open_price) * 100 if open_price else 0.0
        assert isinstance(close_price, float)
        assert isinstance(change_pct, float)
        return {"ticker": ticker.upper(), "open": open_price, "close": close_price, "change_pct": change_pct}
