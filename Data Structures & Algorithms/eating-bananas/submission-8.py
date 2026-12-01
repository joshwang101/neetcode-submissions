

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()

        left = 1
        right = max(piles)

        res = 0
        
        while left <= right:
            speed = (left + right) // 2
            time = 0
            # compute number of hours to finish bananas
            for pile in piles:
                time += math.ceil(float(pile) / speed)

            if time <= h:
                res = speed
                right = speed - 1
            else:
                left = speed + 1

        return res
            
        

