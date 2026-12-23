# Shortest path in an unweighted graph. O(V + E)
from collections import deque


def fn(graph):
    que = deque([START_NODE])  # nodes left to process
    seen = {START_NODE}  # nodes already discovered
    ans = 0

    while que:
        node = que.popleft()  # FIFO: closest nodes first
        # TODO: logic
        for neighbor in graph[node]:
            if neighbor not in seen:  # only add new nodes
                seen.add(neighbor)  # mark when queued, not when popped
                que.append(neighbor)

    return ans
