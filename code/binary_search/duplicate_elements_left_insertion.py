# First position of target when there are duplicates (bisect_left)
def fn(arr, target):
    left = 0
    right = len(arr)  # one past the end (exclusive)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] >= target:  # keep mid, look further left
            right = mid
        else:
            left = mid + 1  # mid is too small

    return left  # first index with a value >= target
