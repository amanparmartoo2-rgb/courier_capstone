"""Phase 3 - Customer graph and Dijkstra's shortest path.

Graph format: adjacency list  {node: [(neighbour, distance_km), ...]}  (undirected).
Node 0 is the depot. Dijkstra uses a binary heap -> O((V+E) log V).
"""
import heapq
import random

LOCATION_NAMES = {0: "Depot", 1: "Market", 2: "School", 3: "Hospital", 4: "Station",
                  5: "Mall", 6: "Park", 7: "Office"}


class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, w):
        self.adj.setdefault(u, []).append((v, w))
        self.adj.setdefault(v, []).append((u, w))

    def nodes(self):
        return list(self.adj)


def sample_graph():
    g = Graph()
    edges = [(0, 1, 4), (0, 2, 3), (1, 2, 2), (1, 3, 5), (2, 4, 6), (3, 4, 3),
             (3, 5, 4), (4, 6, 5), (5, 6, 2), (5, 7, 6), (6, 7, 3), (2, 7, 9)]
    for u, v, w in edges:
        g.add_edge(u, v, w)
    return g


def random_graph(n, seed=42):
    """Connected random graph: a random spanning chain plus ~3n extra edges."""
    rnd = random.Random(seed)
    g = Graph()
    for v in range(1, n):
        g.add_edge(v, rnd.randint(0, v - 1), rnd.randint(1, 20))
    for _ in range(3 * n):
        u, v = rnd.randint(0, n - 1), rnd.randint(0, n - 1)
        if u != v:
            g.add_edge(u, v, rnd.randint(1, 20))
    return g


def dijkstra(graph, source):
    """Return (dist, prev) from source to every node."""
    dist = {v: float("inf") for v in graph.adj}
    prev = {v: None for v in graph.adj}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                      # stale heap entry
        for v, w in graph.adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def path_to(prev, target):
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]
