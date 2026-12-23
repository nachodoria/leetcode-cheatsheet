# prefix[i] = sum of arr[0..i]. Then sum(i..j) is O(1)
def fn(arr):
    n = len(arr)
    prefix = [arr[0]]  # first prefix is the first item (arr must not be empty)

    for i in range(1, n):
        prefix.append(prefix[-1] + arr[i])  # previous total + current item

    return prefix
