"""Phase 1/2 - Parcel data model and dataset generation."""
from dataclasses import dataclass
import random


@dataclass
class Parcel:
    pid: int          # unique parcel id
    destination: int  # graph node where the parcel must be delivered
    weight: int       # kg (knapsack weight)
    value: int        # importance score (knapsack value) - higher = more important
    deadline: int     # delivery deadline in hours from now (smaller = more urgent)
    priority: int     # 1 = express, 2 = standard, 3 = economy

    def __str__(self):
        return (f"P{self.pid:<3} dest={self.destination:<3} wt={self.weight:<3}kg "
                f"val={self.value:<3} deadline={self.deadline:<3}h prio={self.priority}")


def sample_parcels():
    """Fixed, readable dataset used in the demo (destinations are nodes 1..7)."""
    raw = [
        # pid, dest, wt, val, deadline, prio
        (1, 3, 12, 60, 6, 1), (2, 5, 8, 30, 24, 3), (3, 2, 15, 80, 4, 1),
        (4, 7, 6, 25, 12, 2), (5, 1, 10, 45, 8, 2), (6, 4, 20, 90, 3, 1),
        (7, 6, 5, 15, 48, 3), (8, 3, 9, 40, 10, 2), (9, 5, 14, 55, 7, 1),
        (10, 7, 7, 20, 36, 3), (11, 2, 11, 50, 9, 2), (12, 6, 13, 35, 20, 3),
    ]
    return [Parcel(*r) for r in raw]


def random_parcels(n, num_nodes, seed=42):
    """Random dataset of n parcels, used for performance testing."""
    rnd = random.Random(seed)
    parcels = []
    for i in range(1, n + 1):
        prio = rnd.choice([1, 2, 3])
        parcels.append(Parcel(i, rnd.randint(1, num_nodes - 1),
                              rnd.randint(1, 20), rnd.randint(10, 100),
                              rnd.randint(1, 72), prio))
    return parcels
