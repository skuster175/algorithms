"""Consistent Hashing Shard Planner."""
import bisect
import hashlib


class ConsistentHashRing:
    """Consistent hashing ring with virtual nodes."""

    def __init__(self, num_virtual_nodes: int = 150):
        self.num_virtual_nodes = num_virtual_nodes
        self._ring: dict[int, str] = {}
        self._sorted_keys: list[int] = []
        self._nodes: set[str] = set()

    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node: str) -> None:
        """Add a node with virtual replicas to the ring."""
        self._nodes.add(node)
        for i in range(self.num_virtual_nodes):
            h = self._hash(f"{node}:vn{i}")
            self._ring[h] = node
            bisect.insort(self._sorted_keys, h)

    def remove_node(self, node: str) -> None:
        """Remove a node and all its virtual replicas from the ring."""
        self._nodes.discard(node)
        for i in range(self.num_virtual_nodes):
            h = self._hash(f"{node}:vn{i}")
            if h in self._ring:
                del self._ring[h]
                idx = bisect.bisect_left(self._sorted_keys, h)
                if idx < len(self._sorted_keys) and self._sorted_keys[idx] == h:
                    self._sorted_keys.pop(idx)

    def get_node(self, key: str) -> str | None:
        """Map a key to its responsible node.

        Args:
            key: The key to look up.

        Returns:
            The node responsible for this key, or None if ring is empty.
        """
        if not self._sorted_keys:
            return None
        h = self._hash(key)
        idx = bisect.bisect_right(self._sorted_keys, h)
        if idx >= len(self._sorted_keys):
            idx = 0
        return self._ring[self._sorted_keys[idx]]

    def get_remapped_keys(self, keys: list[str], operation: str, node: str) -> list[str]:
        """Compute which keys would be remapped by adding or removing a node.

        Args:
            keys: List of keys to check.
            operation: "add" or "remove".
            node: The node being added or removed.

        Returns:
            List of keys whose assignment changes.
        """
        before = {k: self.get_node(k) for k in keys}

        if operation == "add":
            self.add_node(node)
        elif operation == "remove":
            self.remove_node(node)

        after = {k: self.get_node(k) for k in keys}

        remapped = [k for k in keys if before[k] != after[k]]

        # Revert
        if operation == "add":
            self.remove_node(node)
        elif operation == "remove":
            self.add_node(node)

        return remapped

    @property
    def nodes(self) -> set[str]:
        return set(self._nodes)
