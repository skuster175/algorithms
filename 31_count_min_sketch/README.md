# Count-Min Sketch

**Difficulty:** Medium-Hard

## Description
Implement a Count-Min Sketch — a probabilistic data structure for estimating the frequency of elements in a data stream. It uses multiple hash functions and a 2D array to provide frequency estimates with bounded over-counting error.

## Purpose
Count-Min Sketch is used in network traffic monitoring, database query optimization, and real-time analytics where exact counts are too expensive. Tests understanding of **probabilistic data structures**, **hash families**, and **space-accuracy tradeoffs**.

## Pseudocode
```
class CountMinSketch:
    init(width, depth):
        table = [[0] * width for _ in range(depth)]
        hash_funcs = generate depth independent hash functions

    add(item, count=1):
        for i in range(depth):
            j = hash_funcs[i](item) % width
            table[i][j] += count

    estimate(item):
        return min(table[i][hash_funcs[i](item) % width] for i in range(depth))
```

## Complexity
- **Time:** O(d) per add/query where d = depth (number of hash functions)
- **Space:** O(w × d)

## Key Concepts
- Probabilistic frequency estimation
- Multiple independent hash functions
- Minimum across rows for estimate (reduces over-counting)
- Error bounds: ε = e/w, δ = e^(-d)
