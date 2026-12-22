class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build adjacency list
        adj = [[] for _ in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        # run bfs from every edge, if its been reached from a previous bfs, skip it
        visited = set()

        def bfs(node):
            q = deque([node])
            visited.add(node)
            while q:
                cur = q.popleft()

                for neighbor in adj[cur]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        q.append(neighbor)
            
        components = 0
        for node in range(n):
            if node not in visited:
                bfs(node)
                components += 1
        
        return components
        

