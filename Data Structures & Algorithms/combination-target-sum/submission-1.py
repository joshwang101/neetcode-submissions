class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []

        def dfs(index, total):
            if total == target:
                res.append(path[:])
                return
            if index == len(nums) or total > target:
                return

            # include number
            path.append(nums[index])
            dfs(index, total + nums[index])

            # skip number
            path.pop()
            dfs(index + 1, total)

        dfs(0, 0)
        return res
