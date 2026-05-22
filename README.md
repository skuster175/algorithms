# Distinguished Engineering Interview — Algorithm Study Guide

A comprehensive algorithm study repository for preparing for a distinguished engineering interview panel. Each problem includes a detailed description with pseudocode, a working Python implementation, tests, and a test runner script.

## Quick Start

```bash
# Run all tests
./run_all_tests.sh

# Run tests for a specific problem
cd 01_transaction_sum_window
./run_tests.sh
```

## Problem Index

### Core Interview Problems (12 Problems)

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 01 | [Transaction Sum Window](01_transaction_sum_window/) | Easy | Sliding window, running sum |
| 02 | [Duplicate Transaction Detector](02_duplicate_transaction_detector/) | Easy | Hash maps, duplicate detection |
| 03 | [PII Masking Utility](03_pii_masking_utility/) | Easy-Medium | String manipulation, regex, compliance |
| 04 | [Alert Rate Limiter](04_alert_rate_limiter/) | Medium | Sliding window, deque, per-user state |
| 05 | [Suspicious Sequence Finder](05_suspicious_sequence_finder/) | Medium | Grouping, time-series, fraud detection |
| 06 | [Idempotent Ingest](06_idempotent_ingest/) | Medium | Deduplication, event ordering |
| 07 | [Reconciliation Diff](07_reconciliation_diff/) | Medium-Hard | Sorted merge, tolerance comparison |
| 08 | [Stream Top-K with Time Decay](08_stream_topk_time_decay/) | Hard | Exponential decay, min-heap |
| 09 | [Consistent Hashing Shard Planner](09_consistent_hashing_shard_planner/) | Hard | Hash ring, virtual nodes, binary search |
| 10 | [Explainability Summary](10_explainability_summary/) | Hard | Feature attribution, statistics, counterfactuals |
| 11 | [Graph Dependency & SoD Checker](11_graph_dependency_sod_checker/) | Hard | Graph traversal, set operations, greedy |
| 12 | [Distributed Reprocessing Planner](12_distributed_reprocessing_planner/) | Very Hard | LPT scheduling, partition assignment |

### Additional Study Problems (27 Problems)

#### Week 1 — Fundamentals & Easy

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 13 | [Two Sum](13_two_sum/) | Easy | Hash map complement lookup |
| 14 | [Valid Anagram](14_valid_anagram/) | Easy | Character frequency counting |
| 15 | [Binary Search](15_binary_search/) | Easy | Divide and conquer, bounds |
| 16 | [Word Frequency Counter](16_word_frequency_counter/) | Easy | Hash map, string processing |
| 17 | [Timestamp Log Parser](17_timestamp_log_parser/) | Easy | Date/time parsing, timezone handling |
| 18 | [Max Subarray (Kadane's)](18_max_subarray_kadanes/) | Easy-Medium | Dynamic programming, running max |

#### Week 2 — Data Structures (Medium)

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 19 | [Sliding Window Maximum](19_sliding_window_maximum/) | Medium | Monotonic deque |
| 20 | [Two Pointer Container](20_two_pointer_container/) | Medium | Two-pointer, area optimization |
| 21 | [LRU Cache](21_lru_cache/) | Medium | Hash map + doubly linked list |
| 22 | [Deduplication Pipeline](22_deduplication_pipeline/) | Medium | Composite keys, strategy pattern |

#### Week 3 — Algorithms & Graphs

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 23 | [BFS Shortest Path](23_bfs_shortest_path/) | Medium | Breadth-first search |
| 24 | [DFS Island Counter](24_dfs_island_counter/) | Medium | DFS flood fill, grid traversal |
| 25 | [Course Schedule (Topological Sort)](25_course_schedule_topological_sort/) | Medium | Kahn's algorithm, cycle detection |
| 26 | [Strongly Connected Components](26_strongly_connected_components/) | Hard | Tarjan's algorithm |
| 27 | [Merge K Sorted Streams](27_merge_k_sorted_streams/) | Medium-Hard | K-way merge, min-heap |
| 28 | [Top K Frequent Elements](28_top_k_frequent_elements/) | Medium | Frequency counting, heap selection |
| 29 | [Trie Autocomplete](29_trie_autocomplete/) | Medium | Prefix tree, DFS collection |
| 30 | [Union-Find Network Connectivity](30_union_find_network_connectivity/) | Medium | Disjoint sets, path compression |

#### Week 4 — Systems & Harder Algorithms

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 31 | [Count-Min Sketch](31_count_min_sketch/) | Medium-Hard | Probabilistic counting, hash families |
| 32 | [Bloom Filter](32_bloom_filter/) | Medium | Probabilistic set membership |
| 33 | [Thread-Safe Counter](33_thread_safe_counter/) | Medium | Locks, concurrent correctness |
| 34 | [Producer-Consumer Queue](34_producer_consumer_queue/) | Medium | Condition variables, bounded buffer |
| 35 | [Token Bucket Rate Limiter](35_token_bucket_rate_limiter/) | Medium | Token bucket algorithm, burst tolerance |

#### Week 5-6 — Domain-Specific & Advanced

| # | Problem | Difficulty | Key Concepts |
|---|---------|-----------|--------------|
| 36 | [Ledger Balance Validator](36_ledger_balance_validator/) | Medium | Sequential validation, audit trail |
| 37 | [Merkle Tree Verifier](37_merkle_tree_verifier/) | Hard | Hash trees, inclusion proofs |
| 38 | [Job Scheduler with Dependencies](38_job_scheduler_with_dependencies/) | Hard | Topological sort, LPT scheduling |
| 39 | [Knapsack Resource Allocator](39_knapsack_resource_allocator/) | Medium-Hard | Dynamic programming, reconstruction |

---

## 6-Week Study Plan

### Week 1 — Fundamentals & Easy Problems
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Review arrays/strings fundamentals, Big-O basics | #13, #14, #15 |
| 2 | Solve Problem 1 (timed). Review edge cases | **#01** |
| 3 | Review hash maps, sets; practice simple problems | #16 |
| 4 | Solve Problem 2 (timed) | **#02** |
| 5 | Implement common utilities (parsing, date/time) | #17 |
| 6 | Solve Problem 3 (timed) | **#03** |
| 7 | Light review and short mock interview (1 problem) | #18 |

### Week 2 — Data Structures (Medium)
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Review queues, sliding window, two-pointer patterns | #19, #20 |
| 2 | Solve Problem 4 (timed) | **#04** |
| 3 | Study maps + dedup patterns and idempotency techniques | #21, #22 |
| 4 | Solve Problem 6 (timed) | **#06** |
| 5 | Practice debugging and writing tests | Review all test files |
| 6 | Solve Problem 5 (timed) | **#05** |
| 7 | Mock interview (pair-program 1 medium problem) | #35 |

### Week 3 — Algorithms & Graphs
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Review BFS/DFS, graph representations | #23, #24 |
| 2 | Solve simpler graph problems (2 problems) | #23, #24 |
| 3 | Solve Problem 11 (timed) | **#11** |
| 4 | Study topological sort and SCCs | #25, #26 |
| 5 | Solve a graph medium problem | #30 |
| 6 | Review heaps and priority queues | #27, #28 |
| 7 | Mock interview (graph + discussion) | #29 |

### Week 4 — Systems & Harder Algorithms
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Study consistent hashing and distributed partitioning | #09 (read) |
| 2 | Solve Problem 9 (timed) | **#09** |
| 3 | Study streaming algorithms and sketches | #31, #32 |
| 4 | Solve Problem 8 (timed) | **#08** |
| 5 | Review concurrency basics and thread-safe structures | #33 |
| 6 | Solve a concurrency/system coding problem | #34 |
| 7 | Mock interview (scale/system problem) | #35 |

### Week 5 — Domain-Specific & Complex Tasks
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Study reconciliation, data integrity, ledger patterns | #36 |
| 2 | Solve Problem 7 (timed) | **#07** |
| 3 | Study explainability basics and feature attribution | #10 (read) |
| 4 | Solve Problem 10 (timed) | **#10** |
| 5 | Practice trade-off explanations for solutions | Review all READMEs |
| 6 | Full-length mock interview (90 min: 1 design + 1 coding) | #37, #39 |
| 7 | Review feedback and fix weak areas | Revisit weak areas |

### Week 6 — Advanced & Dry Runs
| Day | Activity | Problems |
|-----|----------|----------|
| 1 | Study distributed reprocessing and scheduling algorithms | #38 |
| 2 | Solve Problem 12 (attempt; focus on algorithm design) | **#12** |
| 3 | Timed mixed set (1 medium + 1 hard) | #22, #37 |
| 4 | System design quick review tied to code | #09, #38 |
| 5 | Two timed mock interviews with feedback | Full practice |
| 6 | Relaxed review of notes and cheat-sheets | Review all READMEs |
| 7 | Final mock panel (4 interviewers): 2 design + 2 coding | Full simulation |

---

## Each Problem Folder Contains

```
XX_problem_name/
├── README.md          # Algorithm description, purpose, pseudocode, complexity
├── solution.py        # Working Python implementation
├── test_solution.py   # pytest-based test suite
└── run_tests.sh       # Script to run tests for this problem
```

## Requirements

- Python 3.10+
- pytest (`pip install pytest`)
