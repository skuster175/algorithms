"""Bloom Filter — probabilistic set membership."""
import hashlib
import math


class BloomFilter:
    """Space-efficient probabilistic set membership test."""

    def __init__(self, expected_items: int = 1000, fp_rate: float = 0.01):
        """Initialize a Bloom filter with optimal parameters.

        Args:
            expected_items: Expected number of items to insert.
            fp_rate: Desired false positive rate.
        """
        self.size = self._optimal_size(expected_items, fp_rate)
        self.num_hashes = self._optimal_hashes(self.size, expected_items)
        self.bits = bytearray(self.size)
        self._count = 0

    @staticmethod
    def _optimal_size(n: int, p: float) -> int:
        m = -(n * math.log(p)) / (math.log(2) ** 2)
        return max(int(math.ceil(m)), 1)

    @staticmethod
    def _optimal_hashes(m: int, n: int) -> int:
        k = (m / max(n, 1)) * math.log(2)
        return max(int(math.ceil(k)), 1)

    def _hashes(self, item: str) -> list[int]:
        indices = []
        for i in range(self.num_hashes):
            h = hashlib.sha256(f"{i}:{item}".encode()).hexdigest()
            indices.append(int(h, 16) % self.size)
        return indices

    def add(self, item: str) -> None:
        """Add an item to the filter."""
        for idx in self._hashes(item):
            self.bits[idx] = 1
        self._count += 1

    def might_contain(self, item: str) -> bool:
        """Check if an item might be in the set.

        Returns:
            True if possibly in set (may be false positive).
            False if definitely not in set (no false negatives).
        """
        return all(self.bits[idx] == 1 for idx in self._hashes(item))

    @property
    def count(self) -> int:
        return self._count
