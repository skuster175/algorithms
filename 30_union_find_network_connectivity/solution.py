"""Union-Find (Disjoint Set Union) with path compression and union by rank."""


class UnionFind:
    """Disjoint Set Union data structure."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        """Find root of x with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """Merge sets containing x and y. Returns True if they were separate.

        Args:
            x: First element.
            y: Second element.

        Returns:
            True if a merge occurred, False if already connected.
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Check if x and y are in the same set."""
        return self.find(x) == self.find(y)


def count_components_after_edges(
    n: int, edges: list[tuple[int, int]]
) -> list[int]:
    """Return the number of connected components after each edge is added.

    Args:
        n: Number of nodes.
        edges: List of (u, v) edges added in sequence.

    Returns:
        List of component counts after each edge.
    """
    uf = UnionFind(n)
    result: list[int] = []
    for u, v in edges:
        uf.union(u, v)
        result.append(uf.components)
    return result
