"""Deduplication Pipeline."""
from typing import Any, Callable


class DedupPipeline:
    """Streaming deduplication pipeline with configurable strategy."""

    def __init__(
        self,
        key_func: Callable[[dict], str],
        strategy: str = "keep_first",
        window_size: int | None = None,
    ):
        """Initialize the deduplication pipeline.

        Args:
            key_func: Function that extracts the dedup key from a record.
            strategy: "keep_first" or "keep_latest".
            window_size: Optional max number of records to keep in dedup window.
        """
        self.key_func = key_func
        self.strategy = strategy
        self.window_size = window_size
        self._seen: dict[str, dict] = {}
        self._order: list[str] = []
        self._stats = {"total": 0, "duplicates": 0}

    def process(self, record: dict) -> dict | None:
        """Process a single record.

        Returns:
            The record if it's new (or updated under keep_latest), None if duplicate.
        """
        self._stats["total"] += 1
        key = self.key_func(record)

        if self.window_size and len(self._seen) >= self.window_size:
            oldest_key = self._order.pop(0)
            self._seen.pop(oldest_key, None)

        if key in self._seen:
            self._stats["duplicates"] += 1
            if self.strategy == "keep_latest":
                self._seen[key] = record
                return record
            return None

        self._seen[key] = record
        self._order.append(key)
        return record

    def process_batch(self, records: list[dict]) -> list[dict]:
        """Process a batch, returning only non-duplicate records."""
        return [r for r in (self.process(rec) for rec in records) if r is not None]

    def flush(self) -> list[dict]:
        """Return all stored unique records."""
        return list(self._seen.values())

    @property
    def stats(self) -> dict[str, int]:
        return dict(self._stats)
