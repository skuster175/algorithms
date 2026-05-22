"""Token Bucket Rate Limiter."""


class TokenBucket:
    """Rate limiter using the Token Bucket algorithm.

    Allows burst traffic up to bucket capacity, then throttles to refill_rate.
    """

    def __init__(self, capacity: float, refill_rate: float):
        """Initialize the token bucket.

        Args:
            capacity: Maximum number of tokens (burst size).
            refill_rate: Tokens added per second.
        """
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill_time: float = 0.0

    def allow(self, timestamp: float, tokens_needed: float = 1.0) -> bool:
        """Check if a request is allowed, consuming tokens if so.

        Args:
            timestamp: Current time in seconds.
            tokens_needed: Number of tokens to consume.

        Returns:
            True if the request is allowed.
        """
        self._refill(timestamp)
        if self.tokens >= tokens_needed:
            self.tokens -= tokens_needed
            return True
        return False

    def _refill(self, timestamp: float) -> None:
        """Lazily refill tokens based on elapsed time."""
        if timestamp <= self.last_refill_time:
            return
        elapsed = timestamp - self.last_refill_time
        new_tokens = elapsed * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + new_tokens)
        self.last_refill_time = timestamp

    @property
    def available_tokens(self) -> float:
        return self.tokens
