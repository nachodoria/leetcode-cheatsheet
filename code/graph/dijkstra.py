# Shortest paths with non-negative weights. O((V + E) log V)
from heapq import heappop, heappush


def dijkstras(graph: list[list[tuple[int, int]]], source: int) -> list[int]:
    n = len(graph)
    distances = [float('inf')] * n  # unknown distances start at infinity
    distances[source] = 0  # distance to the start is 0
    heap = [(0, source)]  # min-heap of (distance, node)

    while heap:
        curr_dist, node = heappop(heap)  # closest node so far

        # old heap entry, a better path was found
        if curr_dist > distances[node]:
            continue

        for neighbor, weight in graph[node]:
            dist = curr_dist + weight  # distance going through node

            if dist < distances[neighbor]:  # found a shorter path
                distances[neighbor] = dist
                heappush(heap, (dist, neighbor))  # queue the neighbor

    return distances
