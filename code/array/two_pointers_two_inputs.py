# Walk two arrays at the same time (e.g. merging). O(n + m)
def fn(arr1, arr2):
    i = 0  # pointer for arr1
    j = 0  # pointer for arr2
    ans = 0

    while i < len(arr1) and j < len(arr2):  # run while both still have items
        # TODO: logic
        if CONDITION:
            i += 1  # advance in arr1
        else:
            j += 1  # advance in arr2

    while i < len(arr1):  # finish what is left of arr1
        # TODO: logic
        i += 1

    while j < len(arr2):  # finish what is left of arr2
        # TODO: logic
        j += 1

    return ans
