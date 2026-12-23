# Longest / shortest subarray that meets a condition. O(n)
def fn(arr):
    n = len(arr)
    window = 0  # running state of the window (sum, count...)
    left = 0  # left edge of the window
    ans = 0

    for right in range(n):  # right edge grows the window
        # TODO: add arr[right] to window

        while WINDOW_CONDITION_BROKEN:  # shrink until the window is valid again
            # TODO: remove arr[left] from window
            left += 1  # move the left edge

        # TODO: update ans

    return ans  # best answer found
