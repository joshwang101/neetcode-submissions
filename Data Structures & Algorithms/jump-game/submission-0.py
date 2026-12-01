class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in reversed(range(len(nums))):
            jump_length = nums[i]

            if i + jump_length >= goal:
                goal = i
                continue
            
        if goal == 0:
            return True
        return False
            
