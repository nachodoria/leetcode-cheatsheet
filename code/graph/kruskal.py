# Minimum spanning tree: take the cheapest edges first. O(E log E)
# Edges are (weight, u, v). Needs UnionFind (see Data Structures)
def kruskal_mst(n: int, edges: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    mst = []
    uf = UnionFind(n)  # tracks which nodes are connected
    edges.sort()  # cheapest first

    for w, u, v in edges:
        if not uf.connected(u, v):  # skip edges that would make a cycle
            uf.union(u, v)  # connect the two groups
            mst.append((w, u, v))

    return mst
