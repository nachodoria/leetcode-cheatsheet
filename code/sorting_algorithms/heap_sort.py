# Build a max-heap, then pull out the max repeatedly. O(n log n)
def heap_sort(arr: list) -> list:
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):  # build the heap bottom-up
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # move the current max to the end
        heapify(arr, i, 0)  # repair the smaller heap

    return arr

def heapify(arr: list, n: int, i: int) -> None:
    largest = i
    left = 2 * i + 1  # left child
    right = 2 * i + 2  # right child

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != i:  # a child was bigger: swap and keep sifting down
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)
