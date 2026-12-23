# Binary search on the answer: smallest value that passes check()
def fn(arr):
    def check(x):  # True if x works
        return BOOLEAN

    left = MINIMUM_POSSIBLE_ANSWER  # smallest answer to try
    right = MAXIMUM_POSSIBLE_ANSWER  # biggest answer to try

    while left <= right:
        mid = (left + right) // 2

        if check(mid):
            right = mid - 1  # works, try smaller
        else:
            left = mid + 1  # fails, try bigger

    return left  # smallest value that works
