class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        goal = n - 1 # last index

        for i, jump in reversed(list(enumerate(nums[:-1]))):
            if i + jump >= goal: # continue to iterate
                goal = i

        return goal == 0