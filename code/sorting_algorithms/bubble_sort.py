# Swap neighbors until sorted. O(n^2), O(n) if already sorted
def bubble_sort(arr: list) -> None:
    n = len(arr)

    for i in range(n):  # each pass puts the biggest item at the end
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:  # wrong order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:  # no swaps: already sorted
            break
