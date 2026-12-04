"""Phase 4 - Performance testing. Run:  python performance.py
Times each major step on small and larger inputs, writes results.csv and runtime_chart.png.
"""
import csv
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from parcels import random_parcels
from sorting import merge_sort, insertion_sort, parcel_key
from knapsack import knapsack
from graph import random_graph, dijkstra
from routing import nearest_neighbor_route


def timeit(fn, repeat=3):
    best = float("inf")
    for _ in range(repeat):
        t = time.perf_counter()
        result = fn()
        best = min(best, time.perf_counter() - t)
    return best * 1000, result   # milliseconds


def main():
    rows = []

    print("Sorting (n parcels)")
    sort_sizes = [100, 500, 1000, 2000, 4000]
    for n in sort_sizes:
        data = random_parcels(n, 50)
        t_m, out_m = timeit(lambda: merge_sort(data))
        t_i, out_i = timeit(lambda: insertion_sort(data), repeat=1)
        t_b, out_b = timeit(lambda: sorted(data, key=parcel_key))
        assert out_m == out_i == out_b          # correctness check
        rows.append(("sorting", n, "merge_sort", t_m))
        rows.append(("sorting", n, "insertion_sort", t_i))
        rows.append(("sorting", n, "python_sorted", t_b))
        print(f"  n={n:<5} merge={t_m:8.2f}ms insertion={t_i:9.2f}ms builtin={t_b:6.2f}ms")

    print("Knapsack DP (n parcels, capacity 100 kg)")
    knap_sizes = [20, 50, 100, 200, 400]
    for n in knap_sizes:
        data = random_parcels(n, 50)
        t, _ = timeit(lambda: knapsack(data, 100))
        rows.append(("knapsack", n, "dp", t))
        print(f"  n={n:<5} {t:8.2f}ms")

    print("Dijkstra (V nodes, ~4V edges)")
    graph_sizes = [50, 100, 200, 400, 800]
    for v in graph_sizes:
        g = random_graph(v)
        t, _ = timeit(lambda: dijkstra(g, 0))
        rows.append(("dijkstra", v, "heap", t))
        print(f"  V={v:<5} {t:8.2f}ms")

    print("Nearest-Neighbour TSP (k stops on a 300-node graph)")
    g = random_graph(300)
    stop_sizes = [5, 10, 20, 40, 80]
    for k in stop_sizes:
        stops = list(range(1, k + 1))
        t, (_, total, _) = timeit(lambda: nearest_neighbor_route(g, 0, stops), repeat=2)
        rows.append(("nn_tsp", k, "nn", t))
        print(f"  k={k:<5} {t:8.2f}ms  route length={total}")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step", "input_size", "algorithm", "time_ms"])
        w.writerows(rows)

    # ---- chart ----
    fig, ax = plt.subplots(2, 2, figsize=(11, 8))
    def series(step, algo):
        pts = [(r[1], r[3]) for r in rows if r[0] == step and r[2] == algo]
        return [p[0] for p in pts], [p[1] for p in pts]

    for algo in ("merge_sort", "insertion_sort", "python_sorted"):
        x, y = series("sorting", algo); ax[0][0].plot(x, y, marker="o", label=algo)
    ax[0][0].set_title("Sorting: Merge O(n log n) vs Insertion O(n^2)")
    ax[0][0].set_xlabel("parcels (n)"); ax[0][0].legend()
    x, y = series("knapsack", "dp"); ax[0][1].plot(x, y, marker="o", color="tab:green")
    ax[0][1].set_title("Knapsack DP  O(n*W), W=100"); ax[0][1].set_xlabel("parcels (n)")
    x, y = series("dijkstra", "heap"); ax[1][0].plot(x, y, marker="o", color="tab:red")
    ax[1][0].set_title("Dijkstra  O((V+E) log V)"); ax[1][0].set_xlabel("nodes (V)")
    x, y = series("nn_tsp", "nn"); ax[1][1].plot(x, y, marker="o", color="tab:purple")
    ax[1][1].set_title("Nearest-Neighbour TSP (incl. k Dijkstra runs)"); ax[1][1].set_xlabel("stops (k)")
    for a in ax.flat:
        a.set_ylabel("time (ms)"); a.grid(alpha=0.3)
    fig.suptitle("Courier Planning - Runtime of Major Steps", fontsize=14)
    fig.tight_layout()
    fig.savefig("runtime_chart.png", dpi=130)
    print("\nSaved results.csv and runtime_chart.png")


if __name__ == "__main__":
    main()
