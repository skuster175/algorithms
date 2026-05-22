"""Thread-Safe Counter."""
import threading


class ThreadSafeCounter:
    """A counter safe for concurrent access from multiple threads."""

    def __init__(self, initial: int = 0):
        self._value = initial
        self._lock = threading.Lock()

    def increment(self, amount: int = 1) -> int:
        """Atomically increment and return new value."""
        with self._lock:
            self._value += amount
            return self._value

    def decrement(self, amount: int = 1) -> int:
        """Atomically decrement and return new value."""
        with self._lock:
            self._value -= amount
            return self._value

    def get(self) -> int:
        """Get current value."""
        with self._lock:
            return self._value

    def reset(self) -> int:
        """Reset to zero and return previous value."""
        with self._lock:
            prev = self._value
            self._value = 0
            return prev

    def compare_and_set(self, expected: int, new_value: int) -> bool:
        """Atomically set value if current equals expected.

        Args:
            expected: Expected current value.
            new_value: Value to set.

        Returns:
            True if the swap occurred.
        """
        with self._lock:
            if self._value == expected:
                self._value = new_value
                return True
            return False
