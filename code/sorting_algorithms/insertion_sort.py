# Insert each item into the sorted left part. O(n^2)
def insertion_sort(arr: list) -> None:
    n = len(arr)

    for i in range(1, n):
        key = arr[i]  # item to insert

        while i > 0 and key < arr[i - 1]:  # shift bigger items right
            arr[i] = arr[i - 1]
            i -= 1

        arr[i] = key  # drop it into the gap
