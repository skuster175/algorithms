# Deduplication Pipeline

**Difficulty:** Medium

## Description
Implement a pipeline that processes a stream of records, deduplicating by a composite key (e.g., `(source, entity_id, date)`). Support configurable dedup windows, multiple strategies (keep-first, keep-latest), and emit deduplicated results.

## Purpose
Data pipelines frequently encounter duplicates from retries, multiple sources, and replay scenarios. This tests **composite key design**, **window-based deduplication**, and **strategy pattern** implementation — critical for ETL, event processing, and data quality.

## Pseudocode
```
class DedupPipeline:
    init(key_func, strategy="keep_first", window=None):
        self.key_func = key_func
        self.strategy = strategy
        self.window = window
        self.seen = {}

    process(record):
        key = key_func(record)
        if key in seen:
            if strategy == "keep_latest":
                seen[key] = record
            return None  # duplicate
        seen[key] = record
        return record

    flush():
        return list(seen.values())
```

## Complexity
- **Time:** O(1) per record
- **Space:** O(n) for seen records

## Key Concepts
- Composite key design
- Strategy pattern (keep-first vs keep-latest)
- Window-based expiration
