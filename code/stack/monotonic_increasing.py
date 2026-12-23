# Stack stays sorted small -> big. Finds the next smaller element. O(n)
def fn(arr):
    stack = []
    ans = 0

    for num in arr:
        while stack and stack[-1] > num:  # pop everything bigger than num
            # TODO: logic
            stack.pop()
        stack.append(num)  # push num, the order is still increasing

    return ans
