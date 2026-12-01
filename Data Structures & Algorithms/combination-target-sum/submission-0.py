class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []

        def dfs(index, total):
            if sum(path) > target or index == len(nums):
                return
            elif sum(path) == target:
                res.append(path[:])

            for j in range(index, len(nums)):
                path.append(nums[j])
                dfs(j, total + nums[j])
                path.pop()

        dfs(0, 0)
        return res