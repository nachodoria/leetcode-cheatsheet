class UnionFind:
    def __init__(self, n: int) -> None:
        self.root = list(range(n))  # each item starts as its own group
        self.rank = [1] * n  # estimated tree height

    def find(self, a: int) -> int:
        # follow parents up to the group leader
        return a if a == self.root[a] else self.find(self.root[a])

    def union(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a != root_b:  # only merge different groups
            if self.rank[root_a] < self.rank[root_b]:
                # shorter tree goes under the taller one
                self.root[root_a] = root_b
            elif self.rank[root_a] > self.rank[root_b]:
                self.root[root_b] = root_a
            else:
                self.root[root_b] = root_a
                # equal heights: the new tree is one taller
                self.rank[root_a] += 1

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)  # same leader = same group

    def __repr__(self) -> str:
        n = len(self.root)
        lines = []
        components = {}

        for i in range(n):
            root = self.find(i)

            if root not in components:
                components[root] = []

            components[root].append(i)

        for component in components.values():
            lines.append(' - '.join(f'({node})' for node in component))

        return '\n'.join(lines)
