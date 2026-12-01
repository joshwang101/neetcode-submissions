class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        longest = 0

        for num in nums:
            if (num - 1) not in set_nums:
                length = 1
                start = num
                while start + 1 in set_nums:
                    length += 1
                    start += 1
                if length > longest:
                    longest = length
        
        return longest


        