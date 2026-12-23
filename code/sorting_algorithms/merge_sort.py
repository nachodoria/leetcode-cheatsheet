# Split in half, sort each half, merge. O(n log n)
def merge_sort(arr: list) -> list:
    n = len(arr)

    if n <= 1:  # 0 or 1 item is already sorted
        return arr

    mid = n // 2  # middle index
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left: list, right: list) -> list:
    output = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # take the smaller front item
            output.append(left[i])
            i += 1
        else:
            output.append(right[j])
            j += 1

    output.extend(left[i:])  # add whatever is left
    output.extend(right[j:])

    return output
