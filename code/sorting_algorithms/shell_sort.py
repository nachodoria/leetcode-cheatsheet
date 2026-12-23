# Insertion sort over shrinking gaps
def shell_sort(arr: list) -> None:
    n = len(arr)
    gaps = [701, 301, 132, 57, 23, 10, 4, 1]  # known good gap sequence

    for gap in gaps:
        for i in range(gap, n):
            tmp = arr[i]  # item to insert
            j = i

            # shift bigger items by one gap
            while j >= gap and arr[j - gap] > tmp:
                arr[j] = arr[j - gap]
                j -= gap

            if j != i:
                arr[j] = tmp  # drop it into place
