"""Count-Min Sketch — probabilistic frequency estimation."""
import hashlib
import math


class CountMinSketch:
    """Count-Min Sketch for approximate frequency counting in streams."""

    def __init__(self, width: int = 1000, depth: int = 5):
        """Initialize the sketch.

        Args:
            width: Number of columns (controls accuracy).
            depth: Number of rows/hash functions (controls confidence).
        """
        self.width = width
        self.depth = depth
        self.table = [[0] * width for _ in range(depth)]
        self._total = 0

    def _hash(self, item: str, seed: int) -> int:
        h = hashlib.md5(f"{seed}:{item}".encode()).hexdigest()
        return int(h, 16) % self.width

    def add(self, item: str, count: int = 1) -> None:
        """Add an item to the sketch.

        Args:
            item: The item to count.
            count: Number of occurrences to add.
        """
        self._total += count
        for i in range(self.depth):
            j = self._hash(item, i)
            self.table[i][j] += count

    def estimate(self, item: str) -> int:
        """Estimate the frequency of an item.

        Returns:
            Estimated count (never less than true count, may over-count).
        """
        return min(self.table[i][self._hash(item, i)] for i in range(self.depth))

    @property
    def total(self) -> int:
        return self._total

    @staticmethod
    def optimal_params(epsilon: float, delta: float) -> tuple[int, int]:
        """Compute optimal width and depth for desired error bounds.

        Args:
            epsilon: Desired error rate (relative to total count).
            delta: Desired failure probability.

        Returns:
            Tuple of (width, depth).
        """
        width = math.ceil(math.e / epsilon)
        depth = math.ceil(math.log(1.0 / delta))
        return width, depth
