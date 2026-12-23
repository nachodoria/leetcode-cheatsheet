# Reverse the list in place. O(n) time, O(1) space
def fn(head):
    prev = None  # the part already reversed
    curr = head  # node being processed

    while curr:
        nxt = curr.next  # save the next node before overwriting it
        curr.next = prev  # point backwards
        prev = curr  # step prev forward
        curr = nxt  # step curr forward

    return prev  # new head
