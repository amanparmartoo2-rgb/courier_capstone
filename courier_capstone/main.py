"""Phase 5 - End-to-end demonstration of the courier planning system.

Run:  python main.py
"""
from parcels import sample_parcels
from sorting import merge_sort
from knapsack import knapsack, print_dp_table
from graph import sample_graph, dijkstra, path_to, LOCATION_NAMES
from routing import nearest_neighbor_route

VAN_CAPACITY = 60   # kg
DEPOT = 0


def name(n):
    return f"{n}({LOCATION_NAMES.get(n, n)})"


def main():
    print("=" * 70)
    print(" COURIER PLANNING SYSTEM  -  Algorithms Capstone")
    print("=" * 70)

    # ---- Phase 2a: sort parcels --------------------------------------
    parcels = sample_parcels()
    print("\n[PHASE 2] Parcels BEFORE sorting:")
    for p in parcels:
        print("  ", p)
    sorted_parcels = merge_sort(parcels)
    print("\nParcels AFTER Merge Sort (priority, then deadline):")
    for p in sorted_parcels:
        print("  ", p)

    # ---- Phase 2b: knapsack ------------------------------------------
    best, chosen, dp = knapsack(sorted_parcels, VAN_CAPACITY)
    print(f"\n0/1 Knapsack DP  (van capacity = {VAN_CAPACITY} kg)")
    print_dp_table(dp, sorted_parcels, VAN_CAPACITY, step=10)
    print(f"\nOptimal total value = {best}")
    print(f"Selected parcels ({len(chosen)}), total weight = {sum(p.weight for p in chosen)} kg:")
    for p in chosen:
        print("  ", p)
    skipped = [p for p in sorted_parcels if p not in chosen]
    print("Left for next trip:", ", ".join(f"P{p.pid}" for p in skipped))

    # ---- Phase 3a: Dijkstra ------------------------------------------
    g = sample_graph()
    dist, prev = dijkstra(g, DEPOT)
    print("\n[PHASE 3] Dijkstra shortest paths from the depot:")
    for node in sorted(g.nodes()):
        if node != DEPOT:
            print(f"  Depot -> {name(node):<12} dist = {dist[node]:>3} km  "
                  f"path = {' -> '.join(map(str, path_to(prev, node)))}")

    # ---- Phase 3b: nearest-neighbour TSP ------------------------------
    stops = [p.destination for p in chosen]
    route, total, full = nearest_neighbor_route(g, DEPOT, stops)
    print("\nNearest-Neighbour delivery route (stop order):")
    print("  " + " -> ".join(name(n) for n in route))
    print("Full road path :", " -> ".join(map(str, full)))
    print(f"Total route length = {total} km")
    print("\nDelivery plan:")
    for n in route[1:-1]:
        ids = ", ".join(f"P{p.pid}" for p in chosen if p.destination == n)
        print(f"  Stop {name(n):<12} deliver: {ids}")
    print("\nDone. Run `python performance.py` for Phase 4 results.")


if __name__ == "__main__":
    main()
