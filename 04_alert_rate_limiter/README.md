# Alert Rate Limiter

**Difficulty:** Medium

## Description
Implement a rate limiter that allows at most N alerts per sliding window of duration T per user. Support an `allow(user, timestamp)` method returning `True`/`False`. Optimize for many users.

## Purpose
Rate limiting is fundamental in distributed systems — protecting APIs, controlling alert fatigue, and preventing abuse. This problem tests understanding of **sliding window algorithms**, **queue-based data structures**, and **per-entity state management**.

## Pseudocode
```
class RateLimiter:
    init(max_alerts, window_size):
        self.max_alerts = max_alerts
        self.window = window_size
        self.user_timestamps = {}   # user -> deque of timestamps

    allow(user, timestamp):
        if user not in user_timestamps:
            user_timestamps[user] = deque()
        q = user_timestamps[user]
        # Evict expired timestamps
        while q and q[0] <= timestamp - window:
            q.popleft()
        if len(q) < max_alerts:
            q.append(timestamp)
            return True
        return False
```

## Complexity
- **Time:** O(1) amortized per call (each timestamp enqueued/dequeued at most once)
- **Space:** O(U × N) where U = users, N = max alerts per window

## Key Concepts
- Sliding window with deque
- Per-user state management
- Amortized O(1) operations
