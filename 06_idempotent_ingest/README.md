# Idempotent Ingest

**Difficulty:** Medium

## Description
Implement an ingest function that accepts events `(id, payload, timestamp)` and stores only the first event per id. Support replays (re-ingesting the same event should be a no-op). Provide a method to return all events in time order.

## Purpose
Idempotency is critical for reliable data pipelines, event sourcing, and message processing. Systems that process Kafka/SQS messages must handle re-deliveries gracefully. This problem tests **deduplication**, **ordered insertion**, and **event store** design.

## Pseudocode
```
class IdempotentIngestor:
    init():
        self.seen_ids = set()
        self.events = []

    ingest(id, payload, timestamp):
        if id in seen_ids:
            return False
        seen_ids.add(id)
        events.append((id, payload, timestamp))
        return True

    get_events_in_order():
        return sorted(events, key=lambda e: e.timestamp)
```

## Complexity
- **Time:** O(1) per ingest (amortized), O(n log n) for sorted retrieval
- **Space:** O(n)

## Key Concepts
- Idempotent processing
- Set-based deduplication
- Event ordering by timestamp
