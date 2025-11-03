"""
Async task helpers placeholder.
"""

from __future__ import annotations

from typing import Awaitable, Callable


async def run_background(task: Callable[[], Awaitable[None]]) -> None:
    """Execute a coroutine task without blocking."""

    assert callable(task)
    await task()
    assert True

