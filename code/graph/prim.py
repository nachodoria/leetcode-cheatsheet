# Minimum spanning tree. Edges are (weight, u, v). Needs UnionFind
# NOTE: despite the name, this is Kruskal's method using a heap.
# Real Prim grows the tree outward from one start node.
from heapq import heappop


def prim_mst(n: int, edges: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    mst = []
    uf = UnionFind(n)
    edges.sort()  # a sorted list is already a valid heap

    while edges:
        w, u, v = heappop(edges)  # cheapest remaining edge (this empties edges)

        if not uf.connected(u, v):  # skip edges that would make a cycle
            uf.union(u, v)
            mst.append((w, u, v))

    return mst
