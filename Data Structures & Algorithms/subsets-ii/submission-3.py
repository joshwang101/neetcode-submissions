class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []
        nums.sort()
        
        def dfs(i):
            if i >= len(nums):
                res.append(path.copy())
                return
            
            # include choice
            path.append(nums[i])
            dfs(i + 1)
        
            # skip choice
            path.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(i + 1)

        dfs(0)
        return res