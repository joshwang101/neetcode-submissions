class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count = 0
        for num in set(nums):
            if (num - 1) not in set(nums): # if the previous value DNE
                length = 1
                while (num + length) in set(nums):
                    length += 1
                max_count = max(max_count, length)
        return max_count