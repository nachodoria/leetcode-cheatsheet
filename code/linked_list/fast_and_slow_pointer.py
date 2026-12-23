# Find the middle or detect a cycle. O(n) time, O(1) space
def fn(head):
    slow = head  # moves 1 step
    fast = head  # moves 2 steps
    ans = 0

    while fast and fast.next:  # stop when fast reaches the end
        # TODO: logic
        slow = slow.next  # 1 step
        fast = fast.next.next  # 2 steps, so slow ends at the middle

    return ans
