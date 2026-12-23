# graph[node] = list of neighbors. O(V + E)
def fn(graph):
    def dfs(node):  # helper that explores from one node
        ans = 0
        # TODO: logic
        for neighbor in graph[node]:  # visit each neighbor
            if neighbor not in seen:  # skip visited nodes (avoids loops)
                seen.add(neighbor)
                ans += dfs(neighbor)  # add the result from that branch

        return ans

    seen = {START_NODE}  # START_NODE is where you begin

    return dfs(START_NODE)
