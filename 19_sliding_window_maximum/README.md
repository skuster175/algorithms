# Sliding Window Maximum

**Difficulty:** Medium

## Description
Given an array `nums` and window size `k`, return the maximum value in each sliding window as it moves from left to right.

## Purpose
An advanced sliding window problem that tests use of a **monotonic deque** for O(n) performance. This pattern is used in real-time monitoring (max latency per window), financial analysis (peak detection), and stream processing.

## Pseudocode
```
function max_sliding_window(nums, k):
    deque = []  # stores indices, front = max
    result = []
    for i in range(len(nums)):
        # Remove elements outside window
        while deque and deque[0] <= i - k:
            deque.popleft()
        # Remove smaller elements from back
        while deque and nums[deque[-1]] <= nums[i]:
            deque.pop()
        deque.append(i)
        if i >= k - 1:
            result.append(nums[deque[0]])
    return result
```

## Complexity
- **Time:** O(n) — each element pushed/popped at most once
- **Space:** O(k) for the deque

## Key Concepts
- Monotonic deque
- Amortized O(1) per element
- Sliding window with auxiliary structure
