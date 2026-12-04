"""Phase 3 - Overall delivery route: Nearest-Neighbour TSP approximation.

1. Run Dijkstra from the depot and from every stop -> shortest distance matrix.
2. Starting at the depot, repeatedly visit the closest unvisited stop.
3. Return to the depot. NN is a heuristic (not always optimal) but runs in O(k^2).
"""
from graph import dijkstra, path_to


def nearest_neighbor_route(graph, depot, stops):
    stops = sorted(set(stops) - {depot})
    sp = {s: dijkstra(graph, s) for s in [depot] + stops}   # node -> (dist, prev)

    route, total, cur = [depot], 0, depot
    remaining = set(stops)
    while remaining:
        nxt = min(remaining, key=lambda s: sp[cur][0][s])
        total += sp[cur][0][nxt]
        route.append(nxt)
        remaining.remove(nxt)
        cur = nxt
    total += sp[cur][0][depot]
    route.append(depot)

    # Expand each leg into the real road path found by Dijkstra.
    full_path = [depot]
    for a, b in zip(route, route[1:]):
        full_path += _leg(sp, a, b)[1:]
    return route, total, full_path


def _leg(sp, a, b):
    """Path from a to b using the predecessor map computed from a."""
    return path_to(sp[a][1], b)
