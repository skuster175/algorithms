"""Strongly Connected Components — Tarjan's Algorithm."""


def tarjan_scc(graph: dict[str, list[str]]) -> list[list[str]]:
    """Find all strongly connected components in a directed graph.

    Args:
        graph: Adjacency list representation of directed graph.

    Returns:
        List of SCCs, each being a list of nodes.
    """
    index_counter = [0]
    stack: list[str] = []
    on_stack: set[str] = set()
    index: dict[str, int] = {}
    lowlink: dict[str, int] = {}
    result: list[list[str]] = []

    def strongconnect(v: str) -> None:
        index[v] = lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack.add(v)

        for w in graph.get(v, []):
            if w not in index:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], index[w])

        if lowlink[v] == index[v]:
            scc: list[str] = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                scc.append(w)
                if w == v:
                    break
            result.append(scc)

    for v in graph:
        if v not in index:
            strongconnect(v)

    return result
