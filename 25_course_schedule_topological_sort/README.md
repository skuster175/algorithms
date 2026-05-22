# Course Schedule — Topological Sort

**Difficulty:** Medium

## Description
Given `n` courses and a list of prerequisites `(a, b)` meaning "b must be taken before a", determine if it's possible to finish all courses (i.e., no cycles). If possible, return a valid ordering.

## Purpose
Topological sorting is essential for **dependency resolution** — build systems, task schedulers, and deployment pipelines all use it. Detecting cycles prevents deadlocks. This tests **Kahn's algorithm** (BFS-based topological sort) and cycle detection.

## Pseudocode
```
function topological_sort(n, prerequisites):
    in_degree = [0] * n
    adj = adjacency list from prerequisites
    for each prereq (a, b):
        adj[b].append(a)
        in_degree[a] += 1
    queue = [node for node if in_degree[node] == 0]
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == n else None  # None = cycle
```

## Complexity
- **Time:** O(V + E)
- **Space:** O(V + E)

## Key Concepts
- Kahn's algorithm (BFS topological sort)
- In-degree tracking
- Cycle detection
