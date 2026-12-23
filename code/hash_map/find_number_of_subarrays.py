# Count subarrays with an exact sum (or count) of k. O(n)
from collections import defaultdict


def fn(arr, k):
    counts = defaultdict(int)  # how often each prefix value was seen
    counts[0] = 1  # the empty prefix has value 0
    ans = curr = 0  # curr = running prefix value

    for num in arr:  # go through every item
        # TODO: logic to change curr
        # earlier prefixes that make a subarray equal to k
        ans += counts[curr - k]
        counts[curr] += 1  # remember the current prefix

    return ans
