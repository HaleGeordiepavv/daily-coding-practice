"""Day 25: Topological sort (Kahn's algorithm).

Orders tasks so every dependency comes first: repeatedly take a
node with indegree zero (nothing left blocking it), emit it, and
drop its outgoing edges. If some nodes never reach indegree zero,
the remaining graph has a cycle and no valid order exists.
"""

from collections import deque


def topological_sort(n, edges):
    """Edges (a, b) mean a before b. Returns order, or None on a cycle."""
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for a, b in edges:
        graph[a].append(b)
        indegree[b] += 1
    queue = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == n else None


if __name__ == "__main__":
    order = topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    assert order[0] == 0 and order[-1] == 3 and sorted(order) == [0, 1, 2, 3]
    assert topological_sort(3, [(0, 1), (1, 2), (2, 0)]) is None  # cycle
    assert topological_sort(3, []) == [0, 1, 2]
    assert topological_sort(0, []) == []
    print("All topological-sort checks passed.")
    print("one valid order =", order)
