# Stream Top-K with Time Decay

**Difficulty:** Hard

## Description
Design and implement a data structure for streaming risk scores that returns the top-K entities by decayed score, where scores decay exponentially with time. Support efficient inserts and queries.

Decay formula: `effective_score = raw_score × e^(-λ × (now - insert_time))`

## Purpose
In real-time risk monitoring, recent events should weigh more heavily than older ones. Exponential time decay is used in fraud scoring, anomaly detection, and priority systems. This tests **heap-based data structures**, **lazy evaluation**, and **mathematical modeling**.

## Pseudocode
```
class StreamTopK:
    init(decay_lambda):
        self.entries = {}   # entity -> (raw_score, timestamp)
        self.decay = decay_lambda

    insert(entity, score, timestamp):
        if entity in entries:
            # accumulate or replace based on policy
            old_score, old_ts = entries[entity]
            decayed_old = old_score * exp(-decay * (timestamp - old_ts))
            entries[entity] = (decayed_old + score, timestamp)
        else:
            entries[entity] = (score, timestamp)

    query_top_k(k, now):
        scored = []
        for entity, (raw, ts) in entries:
            eff = raw * exp(-decay * (now - ts))
            scored.append((entity, eff))
        return top k by eff score (use heap)
```

## Complexity
- **Time:** O(1) insert, O(n log k) query (using min-heap of size k)
- **Space:** O(n) for entity store

## Key Concepts
- Exponential time decay
- Min-heap for top-K selection
- Lazy score evaluation
