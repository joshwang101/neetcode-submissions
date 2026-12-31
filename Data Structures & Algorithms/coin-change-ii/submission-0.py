class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}

        def dfs(remaining, i):
            if remaining == 0:
                return 1
            if remaining < 0:
                return 0
            if (remaining, i) in memo:
                return memo[(remaining, i)]

            res = 0
            for j in range(i, len(coins)):
                res += dfs(remaining - coins[j], j)
                
            memo[(remaining, i)] = res
            return memo[(remaining, i)]

        return dfs(amount, 0)