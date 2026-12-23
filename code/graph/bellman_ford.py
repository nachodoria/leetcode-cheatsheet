# Shortest paths, negative weights allowed. O(V * E)
def bellman_ford(n: int, edges: list[tuple[int, int, int]], source: int) -> list[int]:
    distances = [float('inf')] * n  # unknown distances start at infinity
    distances[source] = 0

    for _ in range(n - 1):  # a shortest path has at most n-1 edges
        for u, v, w in edges:
            # relax: is going through u shorter?
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w

    for u, v, w in edges:  # one extra pass
        # still improving means there is a negative cycle
        if distances[u] != float('inf') and distances[u] + w < distances[v]:
            return []  # no valid answer

    return distances
