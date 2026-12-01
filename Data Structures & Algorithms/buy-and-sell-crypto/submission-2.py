class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxP  = 0

        while r < len(prices):
            profit = prices[r] - prices[l]
            if profit > maxP:
                maxP = profit
            
            if prices[l] > prices[r]: 
                l = r
                r += 1
            else:
                r += 1
        
        return maxP
            
            