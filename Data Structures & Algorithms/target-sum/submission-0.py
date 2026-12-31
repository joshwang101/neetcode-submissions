class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}

        def dfs(i, curSum):
            if i == len(nums):
                return 1 if curSum == target else 0
            if (i, curSum) in memo:
                return memo[(i, curSum)]
            ways = 0
            # add num
            ways += dfs(i + 1, curSum + nums[i])

            # subtract num
            ways += dfs(i + 1, curSum - nums[i])
            memo[(i, curSum)] = ways
            return ways
        
        return dfs(0, 0)