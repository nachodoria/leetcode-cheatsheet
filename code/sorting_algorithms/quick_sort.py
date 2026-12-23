# Split around a pivot. O(n log n) average, O(n^2) worst
def quick_sort(arr: list) -> list:
    n = len(arr)

    if n <= 1:  # 0 or 1 item is already sorted
        return arr

    pivot = arr[n // 2]  # middle item as the pivot
    left = [x for x in arr if x < pivot]  # smaller than the pivot
    # FIXED: keep every copy of the pivot (the source lost duplicates)
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]  # bigger than the pivot

    # sort both sides and join them
    return quick_sort(left) + mid + quick_sort(right)
