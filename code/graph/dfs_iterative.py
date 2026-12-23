# DFS with a stack. O(V + E)
def fn(graph):
    stack = [START_NODE]  # nodes left to process
    seen = {START_NODE}  # nodes already discovered
    ans = 0

    while stack:
        node = stack.pop()  # LIFO: go deep first
        # TODO: logic
        for neighbor in graph[node]:
            if neighbor not in seen:  # only add new nodes
                seen.add(neighbor)
                stack.append(neighbor)

    return ans
