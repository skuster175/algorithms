"""BFS Shortest Path in an unweighted graph."""
from collections import deque


def bfs_shortest_path(
    graph: dict[str, list[str]], source: str, target: str
) -> list[str] | None:
    """Find shortest path from source to target using BFS.

    Args:
        graph: Adjacency list representation.
        source: Starting node.
        target: Destination node.

    Returns:
        List of nodes in the shortest path, or None if no path exists.
    """
    if source == target:
        return [source]
    if source not in graph:
        return None

    queue: deque[tuple[str, list[str]]] = deque([(source, [source])])
    visited: set[str] = {source}

    while queue:
        node, path = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor == target:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None


def bfs_distance(graph: dict[str, list[str]], source: str, target: str) -> int:
    """Return shortest distance, or -1 if unreachable."""
    path = bfs_shortest_path(graph, source, target)
    return len(path) - 1 if path else -1
