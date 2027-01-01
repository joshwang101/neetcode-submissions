class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = set()
        heap = [(0, 0)] # cost, index
        total = 0

        while len(visited) < n:
            cost, index = heapq.heappop(heap)
            if index in visited:
                continue
            visited.add(index)
            total += cost

            x, y = points[index]
            for j in range(n): # every node is a neighbor
                if j not in visited:
                    x2, y2 = points[j]
                    distance = abs(x - x2) + abs(y - y2)
                    heapq.heappush(heap, (distance, j))
                
        return total



            