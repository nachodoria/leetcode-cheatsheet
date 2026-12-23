# Visit the tree level by level. O(n)
from collections import deque


def fn(root):
    que = deque([root])  # start with the root (assumes root is not None)
    ans = 0

    while que:
        current_length = len(que)  # number of nodes on this level
        # TODO: logic for current level
        for _ in range(current_length):  # process exactly one level
            node = que.popleft()  # FIFO: oldest node first
            # TODO: logic
            if node.left:  # queue the next level
                que.append(node.left)
            if node.right:
                que.append(node.right)

    return ans
