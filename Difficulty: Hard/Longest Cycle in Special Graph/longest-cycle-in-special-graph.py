class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
            n = len(adj)
            visited = [False] * n
            timer = [-1] * n
            t = 0
            max_cycle = -1
            for u in range(n):
                if visited[u]:
                    continue
                t_start = t
                while not visited[u]:
                    visited[u] = True
                    timer[u] = t
                    t += 1
                    if adj[u]:
                        u = adj[u][0]
                    else:
                        break
                else:
                    # Check if we haven't reached
                    # an older path
                    if timer[u] >= t_start:
                        max_cycle = max(max_cycle, t - timer[u])
            return max_cycle