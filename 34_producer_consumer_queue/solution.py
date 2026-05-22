"""Producer-Consumer Queue — bounded, thread-safe."""
import threading
from collections import deque


class QueueClosed(Exception):
    """Raised when operating on a closed queue."""
    pass


class BoundedQueue:
    """Thread-safe bounded queue with blocking put/get."""

    def __init__(self, capacity: int):
        self.capacity = capacity
        self._buffer: deque = deque()
        self._lock = threading.Lock()
        self._not_empty = threading.Condition(self._lock)
        self._not_full = threading.Condition(self._lock)
        self._closed = False

    def put(self, item: object, timeout: float | None = None) -> None:
        """Add an item, blocking if full.

        Args:
            item: Item to enqueue.
            timeout: Max seconds to wait (None = forever).

        Raises:
            QueueClosed: If queue has been shut down.
        """
        with self._not_full:
            while len(self._buffer) >= self.capacity and not self._closed:
                if not self._not_full.wait(timeout=timeout):
                    raise TimeoutError("put timed out")
            if self._closed:
                raise QueueClosed("Queue is closed")
            self._buffer.append(item)
            self._not_empty.notify()

    def get(self, timeout: float | None = None) -> object:
        """Remove and return an item, blocking if empty.

        Args:
            timeout: Max seconds to wait (None = forever).

        Returns:
            The dequeued item.

        Raises:
            QueueClosed: If queue is closed and empty.
        """
        with self._not_empty:
            while len(self._buffer) == 0 and not self._closed:
                if not self._not_empty.wait(timeout=timeout):
                    raise TimeoutError("get timed out")
            if len(self._buffer) == 0:
                raise QueueClosed("Queue is closed and empty")
            item = self._buffer.popleft()
            self._not_full.notify()
            return item

    def close(self) -> None:
        """Signal shutdown. Unblocks all waiting producers and consumers."""
        with self._lock:
            self._closed = True
            self._not_empty.notify_all()
            self._not_full.notify_all()

    @property
    def size(self) -> int:
        with self._lock:
            return len(self._buffer)

    @property
    def is_closed(self) -> bool:
        return self._closed
