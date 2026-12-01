class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        for i, num in enumerate(nums):
            length = 1
            while num - 1 in set(nums):
                num -= 1
                length += 1
            
            max_length = max(length, max_length)
        
        return max_length