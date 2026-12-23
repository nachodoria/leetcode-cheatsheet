# Keep only the k biggest (by CRITERIA). O(n log k)
from heapq import heappop, heappush


def fn(arr, k):
    heap = []  # min-heap

    for num in arr:
        # TODO: logic to push onto heap according to problem's criteria
        heappush(heap, (CRITERIA, num))  # CRITERIA is the value you rank by

        if len(heap) > k:  # too many items
            heappop(heap)  # drop the smallest

    # NOTE: items are (CRITERIA, num) pairs, not just num
    return [num for num in heap]
