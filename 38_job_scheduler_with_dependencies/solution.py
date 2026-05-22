"""Job Scheduler with Dependencies."""
import heapq
from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class Job:
    id: str
    duration: int
    dependencies: list[str] = field(default_factory=list)


@dataclass
class ScheduledJob:
    job_id: str
    worker_id: int
    start_time: int
    end_time: int


def schedule_jobs(jobs: list[Job], num_workers: int) -> list[ScheduledJob]:
    """Schedule jobs on parallel workers respecting dependencies.

    Args:
        jobs: List of jobs with durations and dependencies.
        num_workers: Number of parallel workers.

    Returns:
        List of ScheduledJob entries with timing and worker assignments.
    """
    job_map = {j.id: j for j in jobs}
    in_degree: dict[str, int] = {j.id: 0 for j in jobs}
    dependents: dict[str, list[str]] = defaultdict(list)
    completion_time: dict[str, int] = {}

    for j in jobs:
        for dep in j.dependencies:
            dependents[dep].append(j.id)
            in_degree[j.id] += 1

    # Min-heap of (next_available_time, worker_id)
    workers: list[tuple[int, int]] = [(0, i) for i in range(num_workers)]

    # Ready queue: (-duration, job_id) — longest job first
    ready: list[tuple[int, str]] = []
    for j in jobs:
        if in_degree[j.id] == 0:
            heapq.heappush(ready, (-j.duration, j.id))

    schedule: list[ScheduledJob] = []
    # Events: (time, job_id) for when a job completes
    events: list[tuple[int, str]] = []

    while ready or events:
        while ready:
            _, job_id = heapq.heappop(ready)
            job = job_map[job_id]

            earliest_dep_done = max(
                (completion_time[d] for d in job.dependencies), default=0
            )

            avail_time, worker_id = heapq.heappop(workers)
            start = max(avail_time, earliest_dep_done)
            end = start + job.duration

            schedule.append(ScheduledJob(job_id, worker_id, start, end))
            completion_time[job_id] = end
            heapq.heappush(workers, (end, worker_id))

            for dep_id in dependents[job_id]:
                in_degree[dep_id] -= 1
                if in_degree[dep_id] == 0:
                    heapq.heappush(ready, (-job_map[dep_id].duration, dep_id))

        if not ready and any(in_degree[jid] > 0 for jid in in_degree):
            break

    return schedule


def makespan(schedule: list[ScheduledJob]) -> int:
    """Return the total makespan (latest completion time)."""
    if not schedule:
        return 0
    return max(s.end_time for s in schedule)
