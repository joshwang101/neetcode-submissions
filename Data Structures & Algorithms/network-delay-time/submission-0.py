class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))

        distances = {} # vertex : shortest_distance
        heap = [(0, k)]                    # (time, node)
        while heap:
            time, node = heapq.heappop(heap)
            if node in distances:
                continue
            distances[node] = time

            for neighbor, t in adj[node]:
                if neighbor not in distances:
                    heapq.heappush(heap, (time + t, neighbor))
        
        return max(distances.values()) if len(distances) == n else -1