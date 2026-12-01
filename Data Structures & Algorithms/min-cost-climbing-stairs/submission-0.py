class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = [-1] * n

        def dfs(i):
            if i >= n:
                return 0

            if cache[i] != -1:
                return cache[i]

            cache[i] = cost[i] + min(dfs(i + 1), dfs(i + 2))
            return cache[i]

        if dfs(0) < dfs(1):
            return dfs(0)

        return dfs(1)