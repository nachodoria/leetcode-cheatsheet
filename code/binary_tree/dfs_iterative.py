# DFS with your own stack instead of recursion. O(n)
def dfs(root):
    stack = [root]  # start with the root (assumes root is not None)
    ans = 0

    while stack:
        node = stack.pop()  # LIFO: newest node first
        # TODO: logic
        if node.left:  # push the children
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    return ans
