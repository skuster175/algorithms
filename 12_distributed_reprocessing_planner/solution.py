"""Distributed Reprocessing Planner."""
import heapq
from dataclasses import dataclass, field


@dataclass
class Partition:
    id: str
    last_processed_offset: int


@dataclass
class LateEvent:
    partition_id: str
    timestamp: int  # offset/timestamp of the late-arriving event


@dataclass
class WorkerAssignment:
    worker_id: int
    partitions: list[str] = field(default_factory=list)
    total_load: int = 0


@dataclass
class ReprocessPlan:
    assignments: list[WorkerAssignment]
    total_duplicates: int
    max_worker_load: int


def plan_reprocessing(
    partitions: list[Partition],
    late_events: list[LateEvent],
    num_workers: int,
) -> ReprocessPlan:
    """Compute an optimal reprocessing plan.

    Uses LPT (Longest Processing Time first) scheduling to minimize
    the makespan (maximum worker load) and reduce duplicate processing.

    Args:
        partitions: List of partitions with their last processed offsets.
        late_events: List of late-arriving events with their partition and timestamp.
        num_workers: Number of parallel workers available (M).

    Returns:
        ReprocessPlan with worker assignments and estimated metrics.
    """
    late_by_partition: dict[str, list[int]] = {}
    for le in late_events:
        late_by_partition.setdefault(le.partition_id, []).append(le.timestamp)

    partition_costs: list[tuple[int, str, int]] = []
    total_duplicates = 0

    for p in partitions:
        if p.id not in late_by_partition:
            continue
        earliest_late = min(late_by_partition[p.id])
        reprocess_range = p.last_processed_offset - earliest_late
        if reprocess_range <= 0:
            continue
        duplicate_count = reprocess_range - len(late_by_partition[p.id])
        duplicate_count = max(0, duplicate_count)
        total_duplicates += duplicate_count
        partition_costs.append((reprocess_range, p.id, duplicate_count))

    partition_costs.sort(reverse=True)

    effective_workers = min(num_workers, len(partition_costs))
    if effective_workers == 0:
        return ReprocessPlan(assignments=[], total_duplicates=0, max_worker_load=0)

    # Min-heap: (load, worker_id)
    heap: list[tuple[int, int]] = [(0, i) for i in range(effective_workers)]
    assignments: dict[int, WorkerAssignment] = {
        i: WorkerAssignment(worker_id=i) for i in range(effective_workers)
    }

    for cost, part_id, _ in partition_costs:
        load, worker_id = heapq.heappop(heap)
        assignments[worker_id].partitions.append(part_id)
        assignments[worker_id].total_load += cost
        heapq.heappush(heap, (load + cost, worker_id))

    result_assignments = [a for a in assignments.values() if a.partitions]
    max_load = max(a.total_load for a in result_assignments) if result_assignments else 0

    return ReprocessPlan(
        assignments=result_assignments,
        total_duplicates=total_duplicates,
        max_worker_load=max_load,
    )
