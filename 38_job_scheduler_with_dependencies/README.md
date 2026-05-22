# Job Scheduler with Dependencies

**Difficulty:** Hard

## Description
Implement a job scheduler that:
1. Accepts jobs with durations and dependency lists
2. Schedules jobs on M parallel workers respecting dependencies
3. Minimizes total makespan (completion time)
4. Returns a schedule showing when each job starts and on which worker

## Purpose
Job scheduling with dependencies is core to CI/CD systems, build tools (Make, Bazel), data pipeline orchestrators (Airflow), and distributed computing. Tests **topological sorting**, **greedy scheduling**, and **critical path analysis**.

## Pseudocode
```
function schedule(jobs, dependencies, M):
    compute in_degree for each job
    ready = priority_queue of jobs with in_degree 0 (sorted by duration desc)
    workers = [0] * M   # next available time per worker
    schedule = {}

    while ready or pending:
        while ready:
            job = ready.pop()
            earliest = max(completion time of all deps)
            worker = argmin(max(workers[w], earliest))
            schedule[job] = (worker, start_time)
            workers[worker] = start_time + job.duration
            update in_degrees, add newly ready jobs
    return schedule
```

## Complexity
- **Time:** O(J log J + E) where J = jobs, E = dependency edges
- **Space:** O(J + E)

## Key Concepts
- Topological sort for dependency ordering
- Priority queue for longest-first scheduling
- Multi-worker assignment optimization
