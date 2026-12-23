# Count each integer value. O(n + k), k = range of values
def counting_sort(arr: list) -> list:
    max_num = max(arr)
    min_num = min(arr)
    # how many different values are possible
    count_range = max_num - min_num + 1
    count = [0] * count_range
    output = [0] * len(arr)

    for num in arr:
        count[num - min_num] += 1  # count each value

    for i in range(1, count_range):
        count[i] += count[i - 1]  # running total = final positions

    for num in arr[::-1]:  # go backwards to keep equal items in order (stable)
        output[count[num - min_num] - 1] = num
        count[num - min_num] -= 1

    return output
