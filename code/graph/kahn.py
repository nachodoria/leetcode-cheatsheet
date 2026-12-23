# Topological sort of a directed graph. O(V + E)
from collections import defaultdict, deque


def kahn_topological_sort(graph: dict[int, list[int]]) -> list[int]:
    result = []
    indegree = defaultdict(int)  # indegree = number of incoming edges

    for vertices in graph.values():
        for v in vertices:
            indegree[v] += 1

    # start with nodes that have no prerequisites
    que = deque([node for node in graph if not indegree[node]])

    while que:
        node = que.popleft()
        result.append(node)  # add it to the ordering

        for neighbor in graph[node]:
            indegree[neighbor] -= 1  # remove the edge node -> neighbor

            if not indegree[neighbor]:  # all prerequisites are done
                que.append(neighbor)

    # shorter result means the graph has a cycle
    return result if len(result) == len(graph) else []
