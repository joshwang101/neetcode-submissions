class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        half = sum(nums) / 2
        memo = {}

        def dfs(i, curSum):
            if (i, curSum) in memo:
                return memo[(i, curSum)]
            if i == len(nums):
                return False
            
            if curSum == half:
                return True
            memo[(i, curSum)] = dfs(i + 1, curSum + nums[i]) or dfs(i + 1, curSum)
            return memo[(i, curSum)]
        
        return dfs(0, 0)
