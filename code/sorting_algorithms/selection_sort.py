# Pick the smallest item and put it next. O(n^2)
def selection_sort(arr: list) -> None:
    n = len(arr)

    for i in range(n):
        min_i = i  # index of the smallest so far

        for j in range(i + 1, n):  # search the unsorted part
            if arr[j] < arr[min_i]:
                min_i = j

        if min_i != i:
            arr[i], arr[min_i] = arr[min_i], arr[i]  # swap it into place
