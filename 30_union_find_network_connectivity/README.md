# Union-Find — Network Connectivity

**Difficulty:** Medium

## Description
Implement a Union-Find (Disjoint Set Union) data structure with path compression and union by rank. Use it to determine network connectivity: given edges added over time, efficiently answer "are nodes A and B connected?"

## Purpose
Union-Find is optimal for dynamic connectivity problems — network partitioning, Kruskal's MST, image segmentation, and equivalence class detection. Tests **inverse Ackermann amortized** complexity and **tree-based optimization**.

## Pseudocode
```
class UnionFind:
    init(n):
        parent = [i for i in range(n)]
        rank = [0] * n

    find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])  # path compression
        return parent[x]

    union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry: return False
        if rank[rx] < rank[ry]: swap
        parent[ry] = rx
        if rank[rx] == rank[ry]: rank[rx] += 1
        return True

    connected(x, y):
        return find(x) == find(y)
```

## Complexity
- **Time:** O(α(n)) per operation (nearly O(1))
- **Space:** O(n)

## Key Concepts
- Path compression
- Union by rank
- Amortized near-constant operations
