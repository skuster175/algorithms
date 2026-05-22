"""Tests for Job Scheduler with Dependencies."""
from solution import Job, schedule_jobs, makespan


def test_no_dependencies():
    jobs = [Job("A", 3), Job("B", 2), Job("C", 1)]
    sched = schedule_jobs(jobs, num_workers=2)
    assert len(sched) == 3
    assert makespan(sched) <= 4  # A+C on one worker, B on another


def test_chain_dependency():
    jobs = [
        Job("A", 2),
        Job("B", 3, ["A"]),
        Job("C", 1, ["B"]),
    ]
    sched = schedule_jobs(jobs, num_workers=2)
    assert makespan(sched) == 6  # must be sequential


def test_parallel_then_join():
    jobs = [
        Job("A", 2),
        Job("B", 3),
        Job("C", 1, ["A", "B"]),
    ]
    sched = schedule_jobs(jobs, num_workers=2)
    assert makespan(sched) == 4  # A and B parallel, C after both


def test_single_worker():
    jobs = [Job("A", 2), Job("B", 3)]
    sched = schedule_jobs(jobs, num_workers=1)
    assert makespan(sched) == 5


def test_dependency_respected():
    jobs = [
        Job("A", 1),
        Job("B", 1, ["A"]),
    ]
    sched = schedule_jobs(jobs, num_workers=2)
    times = {s.job_id: (s.start_time, s.end_time) for s in sched}
    assert times["B"][0] >= times["A"][1]


def test_empty():
    assert schedule_jobs([], num_workers=2) == []


def test_many_workers():
    jobs = [Job(f"J{i}", 1) for i in range(10)]
    sched = schedule_jobs(jobs, num_workers=10)
    assert makespan(sched) == 1
