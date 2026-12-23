# Visit every node, going deep first. O(n)
def dfs(root):
    if not root:  # base case: empty node
        return

    ans = 0

    # TODO: logic
    dfs(root.left)  # explore the left subtree
    dfs(root.right)  # explore the right subtree

    return ans
