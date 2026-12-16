class Solution:
	def isEulerCircuit(self, adj):
		# code here
		n = len(adj)
		parent = list(range(n))
		def find(i):
		    if i != parent[i]:
		        parent[i] = find(parent[i])
	        return parent[i]

	    degree = [0]*n
	    for i, nbrs in enumerate(adj):
	        for j in nbrs:
	            if i > j:
	                degree[i] += 1
	                degree[j] += 1
	                r1 = find(i)
	                r2 = find(j)
	                parent[r1] = r2 

        roots = {find(i) for i in range(n) if degree[i] > 0}
        if len(roots) > 1: # disconnected graph and they are not isolated
            return 0
        odds = sum(1 for c in degree if c&1 != 0)
        if odds == 0:
            return 2 
        if odds == 2:
            return 1
        return 0
		