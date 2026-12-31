class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def dfs(i, holding):
            if i >= len(prices):
                return 0
            if (i, holding) in memo:
                return memo[(i, holding)]
            # keep
            keep = dfs(i + 1, holding)
    
            # sell
            if holding:
                sell = prices[i] + dfs(i + 2, False)
                memo[(i, holding)] = max(keep, sell)
                return memo[(i, holding)]

            # buy
            if not holding:
                buy = -prices[i] + dfs(i + 1, True)
                memo[(i, holding)] = max(keep, buy)
                return memo[(i, holding)]
        
        return dfs(0, False)