# Start at both ends and move inward. Great for sorted arrays. O(n)
def fn(arr):
    ans = 0  # your result
    left = 0  # first index
    right = len(arr) - 1  # last index

    while left < right:  # stop when the pointers meet
        # TODO: logic with left and right
        if CONDITION:  # CONDITION depends on the problem
            left += 1  # move the left pointer right
        else:
            right -= 1  # move the right pointer left

    return ans
