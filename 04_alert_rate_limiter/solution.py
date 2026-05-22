"""Alert Rate Limiter — sliding window rate limiting per user."""
from collections import defaultdict, deque


class RateLimiter:
    """Rate limiter allowing at most max_alerts per window_size per user."""

    def __init__(self, max_alerts: int, window_size: float):
        self.max_alerts = max_alerts
        self.window_size = window_size
        self.user_timestamps: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, user: str, timestamp: float) -> bool:
        """Check if the user is allowed to send an alert at the given timestamp.

        Args:
            user: User identifier.
            timestamp: Current timestamp.

        Returns:
            True if the alert is allowed, False if rate-limited.
        """
        q = self.user_timestamps[user]
        cutoff = timestamp - self.window_size
        while q and q[0] <= cutoff:
            q.popleft()
        if len(q) < self.max_alerts:
            q.append(timestamp)
            return True
        return False
