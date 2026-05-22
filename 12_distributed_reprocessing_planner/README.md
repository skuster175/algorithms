# Distributed Reprocessing Planner

**Difficulty:** Very Hard

## Description
Given N partitions with last-processed offsets and a list of late-arriving event timestamps per partition, design an algorithm that computes an optimal reprocessing plan minimizing downtime and duplicate processing under a constraint of M parallel workers.

Output: assignment of partitions to workers and reprocess order.

## Purpose
Distributed stream processing systems (Kafka, Flink) must handle late-arriving data and reprocessing. This problem simulates real-world operational planning for data pipelines, testing **scheduling algorithms**, **optimization under constraints**, and **partition assignment strategies**.

## Pseudocode
```
function plan_reprocessing(partitions, late_events, M):
    # Calculate reprocess cost per partition
    costs = []
    for p in partitions:
        earliest_late = min(late_events[p])
        reprocess_range = p.last_offset - earliest_late
        duplicate_estimate = count events in [earliest_late, p.last_offset]
        costs.append((p, reprocess_range, duplicate_estimate))

    # Sort partitions by cost (largest first for LPT scheduling)
    costs.sort(by=reprocess_range, descending)

    # Assign to workers using Longest Processing Time first
    workers = [[] for _ in range(M)]
    worker_loads = [0] * M
    for (partition, cost, _) in costs:
        lightest = argmin(worker_loads)
        workers[lightest].append(partition)
        worker_loads[lightest] += cost

    return workers, worker_loads
```

## Complexity
- **Time:** O(N log N) for sorting + O(N log M) for heap-based assignment
- **Space:** O(N + M)

## Key Concepts
- LPT (Longest Processing Time) scheduling heuristic
- Partition assignment optimization
- Minimizing duplicate processing during rewind
- Parallel worker load balancing
