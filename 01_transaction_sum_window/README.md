# Transaction Sum Window

**Difficulty:** Easy

## Description
Given a stream (array) of transaction amounts and a window size `k`, return the moving average for each window.

## Purpose
This problem tests understanding of the **sliding window** pattern — a fundamental technique for processing sequential data in fixed-size chunks. It's widely used in financial analytics for computing running averages, detecting anomalies in transaction streams, and monitoring real-time metrics.

## Pseudocode
```
function moving_average(transactions, k):
    result = []
    window_sum = 0
    for i from 0 to len(transactions) - 1:
        window_sum += transactions[i]
        if i >= k:
            window_sum -= transactions[i - k]
        if i >= k - 1:
            result.append(window_sum / k)
    return result
```

## Complexity
- **Time:** O(n) — single pass through the array
- **Space:** O(1) extra (excluding output)

## Key Concepts
- Sliding window technique
- Running sum maintenance
- Edge cases: empty array, k > len(array), k = 1
