class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_price = 0
        for i, price in enumerate(prices):
            l = i
            while l > 0:
                l -= 1
                if price - prices[l] > best_price:
                    best_price = price - prices[l]
                
        
        return best_price