class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # a tree is an undirected graph with no cycles
        # all nodes are connected
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        
        def dfs(node, prev_node) -> bool:
            if node in visited:
                return False

            visited.add(node)
            for neighbor in adj[node]:
                if neighbor == prev_node:
                    continue
                if not dfs(neighbor, node):
                    return False
            
            return True

        return dfs(0, -1) and len(visited) == n
