class Solution:
    def jump(self, nums: List[int]) -> int:
        l, r = 0, 0
        num_jumps = 0

        while r < len(nums) - 1:
            max_jump = 0

            # checking inside the window
            for i in range(l, r + 1):
                max_jump = max(max_jump, i + nums[i])
            
            l = r + 1
            r = max_jump
            num_jumps += 1
        
        return num_jumps
            
