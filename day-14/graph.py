"""Day 14: graph traversal (BFS and DFS).

A small undirected graph backed by an adjacency list, with
breadth-first and depth-first traversal plus unweighted
shortest-path lookup via BFS parent pointers.
"""

from collections import deque


class Graph:
    """Undirected graph; vertices can be any hashable values."""

    def __init__(self) -> None:
        self._adj: dict = {}

    def add_vertex(self, vertex) -> None:
        self._adj.setdefault(vertex, [])

    def add_edge(self, a, b) -> None:
        self.add_vertex(a)
        self.add_vertex(b)
        if b not in self._adj[a]:
            self._adj[a].append(b)
        if a not in self._adj[b]:
            self._adj[b].append(a)

    def neighbors(self, vertex) -> list:
        return list(self._adj.get(vertex, []))

    def bfs(self, start) -> list:
        """Visit order of a breadth-first traversal from ``start``."""
        if start not in self._adj:
            return []
        seen = {start}
        order = []
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for nxt in self._adj[vertex]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return order

    def dfs(self, start) -> list:
        """Visit order of an iterative depth-first traversal."""
        if start not in self._adj:
            return []
        seen = set()
        order = []
        stack = [start]
        while stack:
            vertex = stack.pop()
            if vertex in seen:
                continue
            seen.add(vertex)
            order.append(vertex)
            # Push reversed so neighbours are visited in insertion order.
            for nxt in reversed(self._adj[vertex]):
                if nxt not in seen:
                    stack.append(nxt)
        return order

    def shortest_path(self, start, goal):
        """Fewest-edges path from ``start`` to ``goal``, or None."""
        if start not in self._adj or goal not in self._adj:
            return None
        parent = {start: None}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            if vertex == goal:
                break
            for nxt in self._adj[vertex]:
                if nxt not in parent:
                    parent[nxt] = vertex
                    queue.append(nxt)
        if goal not in parent:
            return None
        path = []
        node = goal
        while node is not None:
            path.append(node)
            node = parent[node]
        return path[::-1]


if __name__ == "__main__":
    g = Graph()
    for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"),
                 ("D", "E"), ("F", "G")]:
        g.add_edge(a, b)

    assert g.bfs("A") == ["A", "B", "C", "D", "E"]
    assert g.dfs("A") == ["A", "B", "D", "C", "E"]
    assert g.bfs("F") == ["F", "G"]          # disconnected component
    assert g.bfs("Z") == []                  # unknown vertex
    assert g.shortest_path("A", "E") == ["A", "B", "D", "E"]
    assert g.shortest_path("A", "A") == ["A"]
    assert g.shortest_path("A", "F") is None  # unreachable
    assert g.neighbors("D") == ["B", "C", "E"]

    print("All graph checks passed.")
