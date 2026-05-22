"""Tests for Merkle Tree Verifier."""
import pytest
from solution import MerkleTree


def test_build_tree():
    mt = MerkleTree(["a", "b", "c", "d"])
    assert mt.root is not None
    assert len(mt.root) == 64  # SHA-256 hex


def test_deterministic():
    mt1 = MerkleTree(["a", "b", "c", "d"])
    mt2 = MerkleTree(["a", "b", "c", "d"])
    assert mt1.root == mt2.root


def test_different_data_different_root():
    mt1 = MerkleTree(["a", "b", "c", "d"])
    mt2 = MerkleTree(["a", "b", "c", "e"])
    assert mt1.root != mt2.root


def test_proof_verification():
    data = ["block1", "block2", "block3", "block4"]
    mt = MerkleTree(data)
    for i in range(len(data)):
        proof = mt.generate_proof(i)
        assert MerkleTree.verify_proof(data[i], proof, mt.root)


def test_tampered_data_fails():
    data = ["block1", "block2", "block3", "block4"]
    mt = MerkleTree(data)
    proof = mt.generate_proof(0)
    assert MerkleTree.verify_proof("tampered", proof, mt.root) is False


def test_odd_number_of_blocks():
    data = ["a", "b", "c"]
    mt = MerkleTree(data)
    proof = mt.generate_proof(0)
    assert MerkleTree.verify_proof("a", proof, mt.root)


def test_single_block():
    mt = MerkleTree(["only_one"])
    assert mt.root is not None


def test_empty_raises():
    with pytest.raises(ValueError):
        MerkleTree([])


def test_two_blocks():
    data = ["x", "y"]
    mt = MerkleTree(data)
    for i in range(2):
        proof = mt.generate_proof(i)
        assert MerkleTree.verify_proof(data[i], proof, mt.root)
