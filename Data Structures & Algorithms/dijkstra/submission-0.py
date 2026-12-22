class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = [[] for _ in range(n)]

        for a, b, weight in edges:
            adj[a].append((b, weight))
        
        distances = {}
        heap = [(0, src)]

        while heap:
            weight, node = heapq.heappop(heap)
            if node in distances:
                continue
            distances[node] = weight

            for neighbor, nei_weight in adj[node]:
                if neighbor not in distances:
                    heapq.heappush(heap, (weight + nei_weight, neighbor))
        
        for i in range(n):
            if i not in distances:
                distances[i] = -1
                
        return distances
            
