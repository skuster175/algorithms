"""Tests for Consistent Hashing Shard Planner."""
from solution import ConsistentHashRing


def test_single_node():
    ring = ConsistentHashRing(num_virtual_nodes=10)
    ring.add_node("nodeA")
    assert ring.get_node("key1") == "nodeA"
    assert ring.get_node("key2") == "nodeA"


def test_multiple_nodes_distribution():
    ring = ConsistentHashRing(num_virtual_nodes=100)
    ring.add_node("nodeA")
    ring.add_node("nodeB")
    ring.add_node("nodeC")

    counts: dict[str, int] = {"nodeA": 0, "nodeB": 0, "nodeC": 0}
    for i in range(1000):
        node = ring.get_node(f"key_{i}")
        assert node is not None
        counts[node] += 1

    for count in counts.values():
        assert count > 100  # rough uniformity check


def test_remove_node_minimal_remapping():
    ring = ConsistentHashRing(num_virtual_nodes=50)
    ring.add_node("A")
    ring.add_node("B")
    ring.add_node("C")

    keys = [f"k{i}" for i in range(300)]
    remapped = ring.get_remapped_keys(keys, "remove", "C")
    # Only keys that were on C should remap — roughly 1/3
    assert len(remapped) < 200


def test_add_node_minimal_remapping():
    ring = ConsistentHashRing(num_virtual_nodes=50)
    ring.add_node("A")
    ring.add_node("B")

    keys = [f"k{i}" for i in range(300)]
    remapped = ring.get_remapped_keys(keys, "add", "C")
    # Adding one node to 2 should remap ~1/3 of keys
    assert len(remapped) < 200


def test_empty_ring():
    ring = ConsistentHashRing()
    assert ring.get_node("key") is None


def test_deterministic():
    ring = ConsistentHashRing(num_virtual_nodes=10)
    ring.add_node("X")
    ring.add_node("Y")
    n1 = ring.get_node("test_key")
    n2 = ring.get_node("test_key")
    assert n1 == n2


def test_remove_then_add_back():
    ring = ConsistentHashRing(num_virtual_nodes=10)
    ring.add_node("A")
    ring.add_node("B")
    orig = ring.get_node("key")
    ring.remove_node("B")
    ring.add_node("B")
    restored = ring.get_node("key")
    assert orig == restored
