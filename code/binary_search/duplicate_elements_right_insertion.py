# Position after the last target (bisect_right)
def fn(arr, target):
    left = 0
    right = len(arr)  # one past the end (exclusive)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] > target:  # keep mid, look further left
            right = mid
        else:
            left = mid + 1  # mid can still be <= target, go right

    return left  # first index with a value > target
