"""Tests for Deduplication Pipeline."""
from solution import DedupPipeline


def key_func(r):
    return f"{r['source']}:{r['id']}"


def test_no_duplicates():
    pipe = DedupPipeline(key_func)
    r1 = pipe.process({"source": "A", "id": 1, "val": 10})
    r2 = pipe.process({"source": "B", "id": 1, "val": 20})
    assert r1 is not None
    assert r2 is not None


def test_duplicate_rejected():
    pipe = DedupPipeline(key_func, strategy="keep_first")
    pipe.process({"source": "A", "id": 1, "val": 10})
    result = pipe.process({"source": "A", "id": 1, "val": 99})
    assert result is None
    assert pipe.stats["duplicates"] == 1


def test_keep_latest():
    pipe = DedupPipeline(key_func, strategy="keep_latest")
    pipe.process({"source": "A", "id": 1, "val": 10})
    pipe.process({"source": "A", "id": 1, "val": 99})
    flushed = pipe.flush()
    assert len(flushed) == 1
    assert flushed[0]["val"] == 99


def test_batch_processing():
    pipe = DedupPipeline(key_func)
    records = [
        {"source": "A", "id": 1, "val": 10},
        {"source": "A", "id": 1, "val": 20},
        {"source": "A", "id": 2, "val": 30},
    ]
    result = pipe.process_batch(records)
    assert len(result) == 2


def test_window_eviction():
    pipe = DedupPipeline(key_func, window_size=2)
    pipe.process({"source": "A", "id": 1, "val": 10})
    pipe.process({"source": "A", "id": 2, "val": 20})
    pipe.process({"source": "A", "id": 3, "val": 30})
    # id=1 should be evicted from window, so re-adding should work
    result = pipe.process({"source": "A", "id": 1, "val": 40})
    assert result is not None


def test_stats():
    pipe = DedupPipeline(key_func)
    pipe.process({"source": "A", "id": 1, "val": 10})
    pipe.process({"source": "A", "id": 1, "val": 20})
    pipe.process({"source": "B", "id": 1, "val": 30})
    assert pipe.stats["total"] == 3
    assert pipe.stats["duplicates"] == 1
