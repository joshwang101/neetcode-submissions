class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        starting from index 0
        1. rob 2. skip
        after robbing you can only move i + 2

        """
        cache = [-1] * len(nums)
        def dfs(i):
            if i >= len(nums): # reached the end of the houses
                return 0
            
            if cache[i] != -1:
                return cache[i]
            
            cache[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))

            return cache[i]
        
        return dfs(0)



