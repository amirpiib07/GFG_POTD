class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:

        if len(edges) != V - 1:
            return False

        parent = list(range(V))
        rank = [0] * V

        def findParent(node):
            if parent[node] == node:
                return node

            parent[node] = findParent(parent[node])
            return parent[node]

        def unionSets(u, v):
            pu = findParent(u)
            pv = findParent(v)

            if pu == pv:
                return False

            if rank[pu] < rank[pv]:
                parent[pu] = pv

            elif rank[pu] > rank[pv]:
                parent[pv] = pu

            else:
                parent[pv] = pu
                rank[pu] += 1

            return True

        for u, v in edges:
            if not unionSets(u, v):
                return False

        return True