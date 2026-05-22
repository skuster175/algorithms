"""Tests for Distributed Reprocessing Planner."""
from solution import Partition, LateEvent, plan_reprocessing


def test_basic_plan():
    partitions = [
        Partition("p0", 1000),
        Partition("p1", 2000),
        Partition("p2", 1500),
    ]
    late_events = [
        LateEvent("p0", 800),
        LateEvent("p1", 1500),
        LateEvent("p2", 1200),
    ]
    plan = plan_reprocessing(partitions, late_events, num_workers=2)
    assert len(plan.assignments) == 2
    all_partitions = []
    for a in plan.assignments:
        all_partitions.extend(a.partitions)
    assert sorted(all_partitions) == ["p0", "p1", "p2"]


def test_load_balancing():
    partitions = [
        Partition("p0", 1000),
        Partition("p1", 500),
        Partition("p2", 500),
    ]
    late_events = [
        LateEvent("p0", 0),    # cost 1000
        LateEvent("p1", 0),    # cost 500
        LateEvent("p2", 0),    # cost 500
    ]
    plan = plan_reprocessing(partitions, late_events, num_workers=2)
    loads = sorted([a.total_load for a in plan.assignments])
    assert loads == [1000, 1000]  # LPT: 1000 on one, 500+500 on other


def test_no_late_events():
    partitions = [Partition("p0", 1000)]
    plan = plan_reprocessing(partitions, [], num_workers=2)
    assert plan.assignments == []
    assert plan.total_duplicates == 0


def test_more_workers_than_partitions():
    partitions = [Partition("p0", 1000)]
    late_events = [LateEvent("p0", 500)]
    plan = plan_reprocessing(partitions, late_events, num_workers=10)
    assert len(plan.assignments) == 1


def test_single_worker():
    partitions = [Partition("p0", 1000), Partition("p1", 2000)]
    late_events = [LateEvent("p0", 500), LateEvent("p1", 1000)]
    plan = plan_reprocessing(partitions, late_events, num_workers=1)
    assert len(plan.assignments) == 1
    assert len(plan.assignments[0].partitions) == 2


def test_duplicate_estimation():
    partitions = [Partition("p0", 100)]
    late_events = [LateEvent("p0", 50), LateEvent("p0", 60)]
    plan = plan_reprocessing(partitions, late_events, num_workers=1)
    # reprocess range: 100 - 50 = 50, late events: 2, duplicates: 48
    assert plan.total_duplicates == 48
