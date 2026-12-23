# Find target in a sorted array. O(log n)
def fn(arr, target):
    left = 0  # first index
    right = len(arr) - 1  # last index (inclusive)

    while left <= right:
        mid = (left + right) // 2  # middle index

        if arr[mid] == target:  # found it
            # TODO: logic
            return
        if arr[mid] > target:  # target is on the left side
            right = mid - 1  # drop the right half
        else:
            left = mid + 1  # drop the left half

    return left  # not found: where target would be inserted
