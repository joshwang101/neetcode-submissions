import heapq
import math
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        for point in points:
            dist = math.sqrt(point[0] ** 2 + point[1] ** 2)
            heapq.heappush(min_heap, (dist, point[0], point[1]))

        res = []
        for i in range(k):
            dist, x, y = heapq.heappop(min_heap)
            res.append([x, y])
        return res
