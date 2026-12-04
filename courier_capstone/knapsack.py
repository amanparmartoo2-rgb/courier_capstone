"""Phase 2 - 0/1 Knapsack (Dynamic Programming) for filling one delivery trip.

dp[i][w] = best total value using the first i parcels with capacity w.
  dp[i][w] = dp[i-1][w]                                   if wt_i > w
           = max(dp[i-1][w], dp[i-1][w-wt_i] + val_i)     otherwise
Time O(n*W), space O(n*W) (table kept so we can reconstruct the chosen set).
"""


def knapsack(parcels, capacity):
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        wt, val = parcels[i - 1].weight, parcels[i - 1].value
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if wt <= w and dp[i - 1][w - wt] + val > dp[i][w]:
                dp[i][w] = dp[i - 1][w - wt] + val

    # Backtrack through the table to find which parcels were chosen.
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1].weight
    chosen.reverse()
    return dp[n][capacity], chosen, dp


def print_dp_table(dp, parcels, capacity, step=5):
    """Print a compact view of the DP table (every `step`-th capacity column)."""
    cols = list(range(0, capacity + 1, step))
    print("      cap: " + " ".join(f"{c:>4}" for c in cols))
    for i, row in enumerate(dp):
        label = "none" if i == 0 else f"P{parcels[i-1].pid}"
        print(f"  {label:>8} " + " ".join(f"{row[c]:>4}" for c in cols))
