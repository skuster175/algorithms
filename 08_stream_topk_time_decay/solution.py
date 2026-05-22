"""Stream Top-K with Time Decay."""
import heapq
import math


class StreamTopK:
    """Streaming data structure returning top-K entities by time-decayed score."""

    def __init__(self, decay_lambda: float = 0.01):
        self.decay_lambda = decay_lambda
        self._entries: dict[str, tuple[float, float]] = {}  # entity -> (score, timestamp)

    def insert(self, entity: str, score: float, timestamp: float) -> None:
        """Insert or update an entity's score.

        If the entity already exists, the old score is decayed to the new
        timestamp and the new score is added.

        Args:
            entity: Entity identifier.
            score: Raw risk score.
            timestamp: Time of the score event.
        """
        if entity in self._entries:
            old_score, old_ts = self._entries[entity]
            decayed_old = old_score * math.exp(-self.decay_lambda * (timestamp - old_ts))
            self._entries[entity] = (decayed_old + score, timestamp)
        else:
            self._entries[entity] = (score, timestamp)

    def query_top_k(self, k: int, now: float) -> list[tuple[str, float]]:
        """Return top-K entities by effective (decayed) score.

        Args:
            k: Number of top entities to return.
            now: Current timestamp for decay computation.

        Returns:
            List of (entity, effective_score) tuples, sorted descending by score.
        """
        heap: list[tuple[float, str]] = []

        for entity, (raw_score, ts) in self._entries.items():
            effective = raw_score * math.exp(-self.decay_lambda * (now - ts))
            if len(heap) < k:
                heapq.heappush(heap, (effective, entity))
            elif effective > heap[0][0]:
                heapq.heapreplace(heap, (effective, entity))

        result = [(entity, score) for score, entity in sorted(heap, reverse=True)]
        return result

    @property
    def size(self) -> int:
        return len(self._entries)
