class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        heapq.heapify(heap)

        for x, y in points:
            dist = math.sqrt(((x)**2 + (y)**2))

            heapq.heappush(heap, (dist, x, y))
        
        res = []

        for _ in range(k):
            d, x, y = heapq.heappop(heap)
            res.append([x,y])
        
        print(res)
        return res
