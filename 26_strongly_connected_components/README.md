# Strongly Connected Components (Tarjan's Algorithm)

**Difficulty:** Hard

## Description
Given a directed graph, find all strongly connected components (SCCs). An SCC is a maximal set of vertices where every vertex is reachable from every other vertex in the set.

## Purpose
SCCs are fundamental in dependency analysis, deadlock detection, and compiler optimization (identifying loops). Tarjan's algorithm is one of the most efficient single-pass approaches. This tests **deep DFS understanding** and **stack-based algorithms**.

## Pseudocode
```
function tarjan_scc(graph):
    index_counter = 0
    stack = []
    on_stack = set()
    index = {}
    lowlink = {}
    result = []

    function strongconnect(v):
        index[v] = lowlink[v] = index_counter++
        stack.push(v)
        on_stack.add(v)
        for w in graph[v]:
            if w not in index:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], index[w])
        if lowlink[v] == index[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                scc.append(w)
                if w == v: break
            result.append(scc)

    for v in graph:
        if v not in index:
            strongconnect(v)
    return result
```

## Complexity
- **Time:** O(V + E)
- **Space:** O(V)

## Key Concepts
- Tarjan's algorithm
- DFS discovery and low-link values
- Stack-based SCC extraction
