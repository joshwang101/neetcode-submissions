class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        # find the maximum to find upper bound
        max_pile = piles[len(piles) - 1]

        # find the best time to eat within that maximum
        fastest_time = max_pile
        l, r = 1, max_pile

        while l <= r:
            m = (l + r) // 2
            totalTime = 0
            for pile in piles:
                totalTime += math.ceil(pile / m)
            if totalTime <= h:
                fastest_time = m
                r = m - 1
            else:
                l = m + 1

        return fastest_time