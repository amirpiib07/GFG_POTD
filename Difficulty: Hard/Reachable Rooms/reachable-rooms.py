class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        # First pass: Calculate finishing order
        visited = [False] * n
        order = []

        for i in range(n):
            if visited[i]:
                continue

            stack = [(i, False)]

            while stack:
                u, done = stack.pop()

                if done:
                    order.append(u)
                    continue

                if visited[u]:
                    continue

                visited[u] = True
                stack.append((u, True))

                for v in adj[u]:
                    if not visited[v]:
                        stack.append((v, False))

        # Second pass: Find SCCs in reversed graph
        visited = [False] * n
        comp_id = [-1] * n
        sizes = []

        for u in reversed(order):
            if visited[u]:
                continue

            cid = len(sizes)
            size = 0
            stack = [u]
            visited[u] = True

            while stack:
                node = stack.pop()
                comp_id[node] = cid
                size += 1

                for v in rev[node]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)

            sizes.append(size)

        # Find SCCs with no outgoing edges
        outdegree = [0] * len(sizes)

        for u, v in gates:
            u -= 1
            v -= 1

            if comp_id[u] != comp_id[v]:
                outdegree[comp_id[u]] = 1

        sinks = [i for i in range(len(sizes)) if outdegree[i] == 0]

        if len(sinks) != 1:
            return 0

        return sizes[sinks[0]]