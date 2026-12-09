class Solution {
    bool bfs(int node, vector<bool>& vis, vector<vector<int>>& adj) {
        vis[node] = true;
        queue<pair<int, int>> q;
        q.push({node, -1}); // Push {current_node, parent_node}

        while (!q.empty()) {
            auto [curr, parent] = q.front();
            q.pop();

            for (int neighbor : adj[curr]) {
                if (!vis[neighbor]) {
                    vis[neighbor] = true;
                    q.push({neighbor, curr});
                } 
                // If the neighbor is already visited and is NOT the node we just came from,
                // then there is a cycle.
                else if (neighbor != parent) {
                    return true;
                }
            }
        }
        return false; // No cycle found in this connected component
    }

  public:
    bool isCycle(vector<vector<int>>& adj) {
        int n = adj.size();
        vector<bool> vis(n, false);

        // Loop through all nodes to handle disconnected components
        for (int i = 0; i < n; i++) {
            if (!vis[i] && bfs(i, vis, adj)) {
                return true;
            }
        }
        return false;
    }
};