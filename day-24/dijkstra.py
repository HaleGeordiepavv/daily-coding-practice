"""Day 24: Dijkstra's shortest path.

Greedy on non-negative weights: always settle the unsettled node
with the smallest tentative distance (a min-heap, Day 13, over the
adjacency list from Day 14). Once popped, its distance is final,
because any other route would have to leave the settled set
through a node at least as far away.
"""

import heapq
import math


def dijkstra(graph, start):
    """graph: dict node -> list of (neighbor, weight). Returns distances."""
    dist = {node: math.inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:  # stale heap entry
            continue
        for neighbor, weight in graph[node]:
            nd = d + weight
            if nd < dist[neighbor]:
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
        "E": [],  # unreachable
    }
    dist = dijkstra(graph, "A")
    assert dist == {"A": 0, "B": 3, "C": 1, "D": 4, "E": math.inf}
    assert dijkstra({"X": []}, "X") == {"X": 0}
    print("All Dijkstra checks passed.")
    print("distances from A =", dist)
