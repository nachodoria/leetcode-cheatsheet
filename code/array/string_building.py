# Strings are immutable: collect pieces in a list, then join. O(n)
def fn(strs: list[str]):
    ans = []  # list of pieces

    for char in strs:
        ans.append(char)  # append is O(1)

    return ''.join(ans)  # join once at the end
