class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            largest = heapq.heappop(stones)
            second = heapq.heappop(stones)

            if (largest == second):
                continue
            else:
                largest = largest - second
                heapq.heappush(stones, largest)

        return -stones[0] if len(stones) == 1 else 0
