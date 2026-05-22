# Consistent Hashing Shard Planner

**Difficulty:** Hard

## Description
Implement a consistent hashing ring supporting:
- Adding and removing nodes
- Mapping keys to nodes
- Returning minimal remapped keys on node changes
- Virtual nodes for better load balancing

## Purpose
Consistent hashing is foundational for distributed systems — from database sharding (DynamoDB, Cassandra) to CDN routing and load balancers. Adding/removing nodes should only remap K/N keys on average. This tests **hash ring design**, **binary search on sorted structures**, and **virtual node replication**.

## Pseudocode
```
class ConsistentHashRing:
    init(num_virtual_nodes):
        self.ring = sorted_dict()
        self.vnodes = num_virtual_nodes

    add_node(node):
        for i in 0..vnodes:
            hash_val = hash(f"{node}:{i}")
            ring[hash_val] = node

    remove_node(node):
        for i in 0..vnodes:
            hash_val = hash(f"{node}:{i}")
            del ring[hash_val]

    get_node(key):
        hash_val = hash(key)
        # find first ring position >= hash_val (binary search)
        # if none, wrap around to first
        return ring[position]
```

## Complexity
- **Time:** O(V log(NV)) for add/remove, O(log(NV)) for lookup (V = virtual nodes, N = real nodes)
- **Space:** O(NV)

## Key Concepts
- Hash ring with modular arithmetic
- Virtual nodes for uniform distribution
- Binary search for key-to-node mapping
- Minimal key remapping on topology changes
