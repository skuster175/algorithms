"""Tests for Idempotent Ingest."""
from solution import IdempotentIngestor


def test_single_event():
    ing = IdempotentIngestor()
    assert ing.ingest("e1", "data1", 1.0) is True
    assert ing.count == 1


def test_duplicate_rejected():
    ing = IdempotentIngestor()
    assert ing.ingest("e1", "data1", 1.0) is True
    assert ing.ingest("e1", "data1", 1.0) is False
    assert ing.count == 1


def test_duplicate_different_payload():
    ing = IdempotentIngestor()
    assert ing.ingest("e1", "data1", 1.0) is True
    assert ing.ingest("e1", "different", 2.0) is False
    assert ing.count == 1


def test_events_in_order():
    ing = IdempotentIngestor()
    ing.ingest("e3", "c", 3.0)
    ing.ingest("e1", "a", 1.0)
    ing.ingest("e2", "b", 2.0)
    events = ing.get_events_in_order()
    assert [e.id for e in events] == ["e1", "e2", "e3"]


def test_replay_support():
    ing = IdempotentIngestor()
    ing.ingest("e1", "data1", 1.0)
    ing.ingest("e2", "data2", 2.0)
    # Replay
    ing.ingest("e1", "data1", 1.0)
    ing.ingest("e2", "data2", 2.0)
    assert ing.count == 2


def test_empty_store():
    ing = IdempotentIngestor()
    assert ing.get_events_in_order() == []
    assert ing.count == 0
