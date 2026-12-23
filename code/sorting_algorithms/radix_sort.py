# Sort digit by digit. Non-negative integers only. O(n * digits)
def radix_sort(arr: list) -> None:
    max_val = max(arr)
    exp = 1  # 1s, then 10s, then 100s...

    while max_val // exp > 0:  # while there are digits left
        counting_sort(arr, exp)
        exp *= 10

def counting_sort(arr: list, exp: int) -> None:
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        idx = arr[i] // exp
        count[idx % 10] += 1  # count this digit

    for i in range(1, 10):
        count[i] += count[i - 1]  # running total = final positions

    i = n - 1

    while i >= 0:  # backwards keeps it stable
        idx = arr[i] // exp
        output[count[idx % 10] - 1] = arr[i]
        count[idx % 10] -= 1
        i -= 1

    for i in range(n):
        arr[i] = output[i]  # copy back into arr
