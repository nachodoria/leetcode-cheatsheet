# Stack stays sorted big -> small. Finds the next greater element. O(n)
def fn(arr):
    stack = []
    ans = 0

    for num in arr:
        while stack and stack[-1] < num:  # pop everything smaller than num
            # TODO: logic
            stack.pop()
        stack.append(num)  # push num, the order is still decreasing

    return ans
