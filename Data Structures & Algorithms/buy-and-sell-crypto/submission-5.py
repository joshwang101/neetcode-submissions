class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        best_price = 0

        while r < len(prices):
            best_price = max(best_price, prices[r] - prices[l])
            if prices[l] > prices[r]:
                l = r
            r += 1
        
        return best_price