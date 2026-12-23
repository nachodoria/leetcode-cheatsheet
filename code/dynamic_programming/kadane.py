# Biggest sum of a contiguous subarray. O(n) time, O(1) space
def kadane(arr: list[int]) -> int:
    # start with the first item (arr must not be empty)
    curr_sub = max_sub = arr[0]

    for num in arr[1:]:
        # extend the subarray, or start again at num
        curr_sub = max(curr_sub + num, num)
        max_sub = max(max_sub, curr_sub)  # keep the best seen

    return max_sub
