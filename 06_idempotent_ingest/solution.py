"""Idempotent Ingest — deduplicated event store."""
from dataclasses import dataclass


@dataclass
class Event:
    id: str
    payload: str
    timestamp: float


class IdempotentIngestor:
    """Ingest events, storing only the first occurrence per id."""

    def __init__(self) -> None:
        self._seen: set[str] = set()
        self._events: list[Event] = []

    def ingest(self, event_id: str, payload: str, timestamp: float) -> bool:
        """Ingest an event. Returns True if stored, False if duplicate.

        Args:
            event_id: Unique event identifier.
            payload: Event payload data.
            timestamp: Event timestamp.

        Returns:
            True if the event was new and stored, False if it was a duplicate.
        """
        if event_id in self._seen:
            return False
        self._seen.add(event_id)
        self._events.append(Event(event_id, payload, timestamp))
        return True

    def get_events_in_order(self) -> list[Event]:
        """Return all stored events sorted by timestamp."""
        return sorted(self._events, key=lambda e: e.timestamp)

    @property
    def count(self) -> int:
        """Number of unique events stored."""
        return len(self._events)
