# Bloom Filter

**Difficulty:** Medium

## Description
Implement a Bloom filter — a space-efficient probabilistic data structure for set membership testing. It may produce false positives but never false negatives. Support `add(item)` and `might_contain(item)`.

## Purpose
Bloom filters are used in databases (avoiding disk reads for non-existent keys), network routers (URL filtering), and distributed caches. Tests understanding of **bit arrays**, **multiple hash functions**, and **probabilistic guarantees**.

## Pseudocode
```
class BloomFilter:
    init(size, num_hashes):
        bits = [0] * size
        k = num_hashes

    add(item):
        for i in 0..k:
            idx = hash_i(item) % size
            bits[idx] = 1

    might_contain(item):
        for i in 0..k:
            idx = hash_i(item) % size
            if bits[idx] == 0:
                return False
        return True  # probably in set
```

## Complexity
- **Time:** O(k) per operation where k = number of hash functions
- **Space:** O(m) bits

## Key Concepts
- Bit array with multiple hash functions
- False positive rate: (1 - e^(-kn/m))^k
- No false negatives guarantee
- Space-efficiency tradeoff
