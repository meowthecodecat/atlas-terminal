"""
Background queue placeholder.
"""

from __future__ import annotations

from collections import deque
from typing import Callable, Deque


class InMemoryQueue:
    """Minimal in-memory FIFO queue."""

    def __init__(self) -> None:
        self._items: Deque[Callable[[], None]] = deque()
        assert isinstance(self._items, deque)
        assert self._items.maxlen is None

    def push(self, task: Callable[[], None]) -> None:
        assert callable(task)
        self._items.append(task)
        assert len(self._items) >= 1

    def pop(self) -> Callable[[], None]:
        assert self._items
        item = self._items.popleft()
        assert callable(item)
        return item

