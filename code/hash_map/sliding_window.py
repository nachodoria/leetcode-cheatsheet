# Sliding window that uses a set / map to track its contents. O(n)
def fn(arr):
    window = set()  # what is inside the window
    ans = 0
    left = 0  # left edge of the window

    for right, ELEMENT in enumerate(arr):  # ELEMENT is the value at index right
        # TODO: add arr[right] to window

        while WINDOW_CONDITION_BROKEN:  # shrink until the window is valid again
            # TODO: remove arr[left] from window
            left += 1  # move the left edge

        # TODO: update ans

    return ans
