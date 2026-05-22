# BFS Shortest Path

**Difficulty:** Medium

## Description
Given an unweighted graph represented as an adjacency list, find the shortest path from a source node to a target node using Breadth-First Search. Return both the distance and the path.

## Purpose
BFS is the standard algorithm for shortest paths in unweighted graphs. It's foundational for network analysis, social graph traversal, and dependency resolution — all common in system design and platform engineering.

## Pseudocode
```
function bfs_shortest_path(graph, source, target):
    queue = [(source, [source])]
    visited = {source}
    while queue:
        node, path = queue.popleft()
        if node == target:
            return path
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None  # no path
```

## Complexity
- **Time:** O(V + E)
- **Space:** O(V)

## Key Concepts
- Breadth-First Search
- Level-by-level exploration
- Path reconstruction
