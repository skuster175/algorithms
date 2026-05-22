# Merkle Tree Verifier

**Difficulty:** Hard

## Description
Implement a Merkle tree for verifying data integrity. Given a set of data blocks, build a binary hash tree where:
- Leaf nodes = hash of each data block
- Internal nodes = hash of concatenated children
- Root hash represents entire dataset

Support building the tree, generating inclusion proofs, and verifying proofs.

## Purpose
Merkle trees are used in blockchains (Bitcoin, Ethereum), certificate transparency, version control (Git), and distributed databases for **efficient integrity verification**. Tests **recursive tree construction**, **proof generation**, and **cryptographic hashing**.

## Pseudocode
```
function build_merkle(data_blocks):
    leaves = [hash(block) for block in data_blocks]
    if odd number, duplicate last
    while len(nodes) > 1:
        next_level = []
        for i in range(0, len(nodes), 2):
            next_level.append(hash(nodes[i] + nodes[i+1]))
        nodes = next_level
    return root = nodes[0]

function generate_proof(index, tree):
    proof = []
    for each level from leaf to root:
        sibling = get_sibling(index)
        proof.append((sibling_hash, direction))
        index = parent(index)
    return proof

function verify_proof(leaf_hash, proof, root_hash):
    current = leaf_hash
    for sibling_hash, direction in proof:
        if direction == "left":
            current = hash(sibling_hash + current)
        else:
            current = hash(current + sibling_hash)
    return current == root_hash
```

## Complexity
- **Time:** O(n) to build, O(log n) to prove/verify
- **Space:** O(n) for tree, O(log n) for proof

## Key Concepts
- Cryptographic hash trees
- Inclusion proof generation
- Efficient integrity verification
