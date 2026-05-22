# Suspicious Sequence Finder

**Difficulty:** Medium

## Description
Given transactions (user, timestamp, location), find users with at least M transactions in different locations within a timeframe T (possible account takeover indicator).

## Purpose
Fraud detection in financial systems relies on identifying impossible travel or rapid location changes. This problem tests **grouping by key**, **sorted traversal**, and **sliding window over grouped data** — patterns common in security analytics and anomaly detection pipelines.

## Pseudocode
```
function find_suspicious(transactions, M, T):
    group_by_user = group transactions by user, sorted by timestamp
    suspicious = set()
    for user, txns in group_by_user:
        for i in range(len(txns)):
            locations = set()
            j = i
            while j < len(txns) and txns[j].timestamp - txns[i].timestamp <= T:
                locations.add(txns[j].location)
                j += 1
            if len(locations) >= M:
                suspicious.add(user)
                break
    return suspicious
```

## Complexity
- **Time:** O(n log n) for sorting + O(n × w) for windowed scan where w is average window size
- **Space:** O(n)

## Key Concepts
- Grouping and sorting by key
- Sliding window over time-series data
- Anomaly/fraud detection pattern
