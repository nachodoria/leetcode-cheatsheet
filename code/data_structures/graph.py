# NOTE: __repr__ needs Python 3.12+ (same quotes inside an f-string)
class Graph:
    def __init__(self) -> None:
        self.graph = {}  # adjacency list: vertex -> neighbors

    def add_vertex(self, vertex: str) -> None:
        if vertex not in self.graph:
            self.graph[vertex] = []  # new vertex with no edges

    def add_edge(self, a: str, b: str) -> None:
        self.add_vertex(a)
        self.add_vertex(b)
        self.graph[a].append(b)  # undirected, so link both ways
        self.graph[b].append(a)

    def get_neighbors(self, vertex: str) -> list[str]:
        return self.graph.get(vertex, [])  # empty list if the vertex is unknown

    def __repr__(self) -> str:
        output = ''

        for vertex, neighbors in self.graph.items():
            output += f'{vertex} - {' - '.join(neighbors)}\n'

        return output
