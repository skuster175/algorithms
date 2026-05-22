# Merge K Sorted Streams

**Difficulty:** Medium-Hard

## Description
Given K sorted iterables (lists/generators), merge them into a single sorted output. Use a min-heap for efficient merging.

## Purpose
Merging sorted streams is fundamental in database merge-sorts, external sorting, log aggregation, and distributed system data merging. Tests **heap operations** and **iterator handling**.

## Pseudocode
```
function merge_k_sorted(streams):
    heap = []
    for i, stream in enumerate(streams):
        first = next(stream)
        heap.push((first, i, stream))
    result = []
    while heap:
        val, idx, stream = heap.pop_min()
        result.append(val)
        next_val = next(stream, None)
        if next_val is not None:
            heap.push((next_val, idx, stream))
    return result
```

## Complexity
- **Time:** O(N log K) where N = total elements, K = number of streams
- **Space:** O(K) for the heap

## Key Concepts
- Min-heap for K-way merge
- Iterator/generator patterns
- External sort building block
