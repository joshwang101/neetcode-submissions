class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 0
        max_profit = 0

        while r < len(prices):
            profit = prices[r] - prices[l]

            if prices[r] < prices[l]:
                l = r

            max_profit = max(profit, max_profit)
            r += 1

        return max_profit
