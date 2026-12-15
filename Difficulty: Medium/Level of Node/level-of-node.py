from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        # code here
        n = len(adj)
        q = deque()
        vis = [False] * n
        q.append((0, 0))
        vis[0] = True
        
        while q:
            node, level = q.popleft()
            if node == x:
                return level
            for u in adj[node]:
                if not vis[u]:
                    vis[u] = True
                    q.append((u, level + 1))
                    
        return -1