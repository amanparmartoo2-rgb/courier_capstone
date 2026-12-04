"""Phase 2 - Parcel sorting.

Merge Sort is chosen as the "best" algorithm because:
  * O(n log n) in best, average AND worst case (insertion/bubble are O(n^2)),
  * it is stable, so parcels with equal keys keep their original order.
Insertion sort is also provided so Phase 4 can compare the two.
"""


def parcel_key(p):
    """Sort order: express first (priority), then earliest deadline, then pid."""
    return (p.priority, p.deadline, p.pid)


def merge_sort(items, key=parcel_key):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   # <= keeps the sort stable
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def insertion_sort(items, key=parcel_key):
    """O(n^2) baseline, used only for the performance comparison."""
    arr = list(items)
    for i in range(1, len(arr)):
        cur = arr[i]
        j = i - 1
        while j >= 0 and key(arr[j]) > key(cur):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = cur
    return arr
