"""Merkle Tree Verifier."""
import hashlib


def _hash(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()


class MerkleTree:
    """Binary Merkle tree for data integrity verification."""

    def __init__(self, data_blocks: list[str]):
        if not data_blocks:
            raise ValueError("Cannot build Merkle tree from empty data")
        self.data_blocks = data_blocks
        self.leaves = [_hash(block) for block in data_blocks]
        self.tree: list[list[str]] = []
        self._build()

    def _build(self) -> None:
        level = list(self.leaves)
        if len(level) % 2 == 1:
            level.append(level[-1])
        self.tree.append(level)

        while len(level) > 1:
            next_level = []
            for i in range(0, len(level), 2):
                combined = _hash(level[i] + level[i + 1])
                next_level.append(combined)
            if len(next_level) > 1 and len(next_level) % 2 == 1:
                next_level.append(next_level[-1])
            self.tree.append(next_level)
            level = next_level

    @property
    def root(self) -> str:
        return self.tree[-1][0]

    def generate_proof(self, index: int) -> list[tuple[str, str]]:
        """Generate an inclusion proof for a data block at given index.

        Args:
            index: Index of the data block in the original list.

        Returns:
            List of (sibling_hash, direction) tuples where direction
            is "left" or "right" indicating the sibling's position.
        """
        if index < 0 or index >= len(self.data_blocks):
            raise IndexError(f"Index {index} out of range")

        proof: list[tuple[str, str]] = []
        idx = index
        if len(self.leaves) % 2 == 1 and idx == len(self.leaves):
            idx = len(self.leaves) - 1

        for level in self.tree[:-1]:
            if idx % 2 == 0:
                sibling_idx = idx + 1
                direction = "right"
            else:
                sibling_idx = idx - 1
                direction = "left"
            if sibling_idx < len(level):
                proof.append((level[sibling_idx], direction))
            idx //= 2

        return proof

    @staticmethod
    def verify_proof(
        leaf_data: str,
        proof: list[tuple[str, str]],
        expected_root: str,
    ) -> bool:
        """Verify a Merkle inclusion proof.

        Args:
            leaf_data: The original data block content.
            proof: List of (sibling_hash, direction) tuples.
            expected_root: The expected root hash.

        Returns:
            True if the proof is valid.
        """
        current = _hash(leaf_data)
        for sibling_hash, direction in proof:
            if direction == "left":
                current = _hash(sibling_hash + current)
            else:
                current = _hash(current + sibling_hash)
        return current == expected_root
