class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        heapq.heapify(distances)
        for x1, y1 in points:
            distance = math.sqrt((x1)**2 + (y1)**2)
            heapq.heappush(distances, (distance, x1, y1))
        
        res = []
        for _ in range(k):
            _, x, y = heapq.heappop(distances)
            res.append([x,y])
        
        return res

       