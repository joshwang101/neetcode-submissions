class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [i for i in range(len(edges) + 1)]
        rank = [1] * (len(edges) + 1)

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(u, v):
            leader_u = find(u)
            leader_v = find(v)
            if leader_u == leader_v: # in same group
                return False

            if rank[leader_u] < rank[leader_v]:
                parent[leader_u] = leader_v
                rank[leader_v] += rank[leader_u]
            else:
                parent[leader_v] = leader_u
                rank[leader_u] += rank[leader_v]

            return True
        
        for u, v in edges:
            if not union(u, v):
                return [u, v]