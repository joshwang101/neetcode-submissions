from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        longest = 1

        for num in num_set:
            if num - 1 not in num_set:
                start = num
                curLength = 1
                while start + 1 in num_set:
                    curLength += 1
                    longest = max(longest, curLength)
                    start += 1

        return longest
