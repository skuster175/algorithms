# Duplicate Transaction Detector

**Difficulty:** Easy

## Description
Given a list of transactions, each with an `id`, `timestamp`, and `amount`, detect duplicate IDs and return the earliest duplicate timestamp per ID.

## Purpose
Duplicate detection is critical in payment processing, event logging, and data pipelines. This problem tests mastery of **hash maps** for O(1) lookups and understanding of how to track first-seen vs. duplicate occurrences in streaming data.

## Pseudocode
```
function detect_duplicates(transactions):
    seen = {}          # id -> first timestamp
    duplicates = {}    # id -> earliest duplicate timestamp
    for tx in transactions:
        if tx.id in seen:
            if tx.id not in duplicates or tx.timestamp < duplicates[tx.id]:
                duplicates[tx.id] = tx.timestamp
        else:
            seen[tx.id] = tx.timestamp
    return duplicates
```

## Complexity
- **Time:** O(n)
- **Space:** O(n)

## Key Concepts
- Hash map for duplicate detection
- Tracking first occurrence vs. duplicates
- Handling timestamp ordering
