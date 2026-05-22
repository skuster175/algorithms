# Token Bucket Rate Limiter

**Difficulty:** Medium

## Description
Implement a Token Bucket rate limiter. Tokens are added to a bucket at a fixed rate up to a maximum capacity. Each request consumes one token. If the bucket is empty, the request is rejected.

## Purpose
Token Bucket is an alternative to sliding window rate limiting, offering **burst tolerance** — accumulated unused capacity can handle traffic spikes. Used in API gateways, network QoS, and cloud service throttling. Complements Problem 04 (Alert Rate Limiter).

## Pseudocode
```
class TokenBucket:
    init(capacity, refill_rate):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate  # tokens per second
        self.last_refill = current_time()

    allow():
        refill()
        if tokens >= 1:
            tokens -= 1
            return True
        return False

    refill():
        now = current_time()
        elapsed = now - last_refill
        new_tokens = elapsed * refill_rate
        tokens = min(capacity, tokens + new_tokens)
        last_refill = now
```

## Complexity
- **Time:** O(1)
- **Space:** O(1)

## Key Concepts
- Token bucket algorithm
- Lazy refill (compute on demand)
- Burst tolerance vs steady rate
