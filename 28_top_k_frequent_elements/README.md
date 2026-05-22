# Top K Frequent Elements

**Difficulty:** Medium

## Description
Given an integer array `nums` and integer `k`, return the `k` most frequent elements. The answer may be in any order.

## Purpose
Frequency analysis with top-K selection is common in analytics dashboards, log analysis, and recommendation systems. Tests **hash map counting** combined with **heap selection** for optimal performance.

## Pseudocode
```
function top_k_frequent(nums, k):
    counts = frequency_count(nums)
    heap = min-heap of size k
    for elem, count in counts:
        if len(heap) < k:
            heap.push((count, elem))
        elif count > heap.peek():
            heap.replace((count, elem))
    return [elem for count, elem in heap]
```

## Complexity
- **Time:** O(n log k) using heap, or O(n) using bucket sort
- **Space:** O(n)

## Key Concepts
- Frequency counting with hash maps
- Min-heap for top-K selection
- Bucket sort alternative for O(n)
