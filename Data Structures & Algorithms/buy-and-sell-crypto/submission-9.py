from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        maxProfit = 0

        for r in range(len(prices)):
            profit = prices[r] - prices[l]
            maxProfit = max(maxProfit, profit)

            if prices[l] > prices[r]:
                l = r

        return maxProfit
