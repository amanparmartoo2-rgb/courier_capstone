"""Correctness tests.  Run:  python -m unittest -v"""
import itertools
import unittest

from parcels import Parcel, random_parcels
from sorting import merge_sort, insertion_sort, parcel_key
from knapsack import knapsack
from graph import Graph, dijkstra, path_to, random_graph
from routing import nearest_neighbor_route


class TestSorting(unittest.TestCase):
    def test_matches_builtin(self):
        data = random_parcels(300, 20)
        self.assertEqual(merge_sort(data), sorted(data, key=parcel_key))
        self.assertEqual(insertion_sort(data), sorted(data, key=parcel_key))

    def test_empty_and_single(self):
        self.assertEqual(merge_sort([]), [])
        p = Parcel(1, 1, 1, 1, 1, 1)
        self.assertEqual(merge_sort([p]), [p])


class TestKnapsack(unittest.TestCase):
    def test_against_brute_force(self):
        data = random_parcels(12, 10, seed=7)
        best, chosen, _ = knapsack(data, 40)
        brute = 0
        for r in range(len(data) + 1):
            for combo in itertools.combinations(data, r):
                if sum(p.weight for p in combo) <= 40:
                    brute = max(brute, sum(p.value for p in combo))
        self.assertEqual(best, brute)
        self.assertLessEqual(sum(p.weight for p in chosen), 40)
        self.assertEqual(sum(p.value for p in chosen), best)

    def test_nothing_fits(self):
        self.assertEqual(knapsack([Parcel(1, 1, 50, 10, 1, 1)], 10)[0], 0)


class TestGraph(unittest.TestCase):
    def setUp(self):
        self.g = Graph()
        for u, v, w in [(0, 1, 7), (0, 2, 2), (2, 1, 3), (1, 3, 1)]:
            self.g.add_edge(u, v, w)

    def test_dijkstra(self):
        dist, prev = dijkstra(self.g, 0)
        self.assertEqual(dist[1], 5)
        self.assertEqual(dist[3], 6)
        self.assertEqual(path_to(prev, 3), [0, 2, 1, 3])

    def test_route_returns_to_depot(self):
        route, total, full = nearest_neighbor_route(self.g, 0, [1, 3])
        self.assertEqual(route[0], 0)
        self.assertEqual(route[-1], 0)
        self.assertEqual(set(route), {0, 1, 3})
        self.assertEqual(total, 12)

    def test_random_graph_connected(self):
        dist, _ = dijkstra(random_graph(100), 0)
        self.assertTrue(all(d < float("inf") for d in dist.values()))


if __name__ == "__main__":
    unittest.main()
