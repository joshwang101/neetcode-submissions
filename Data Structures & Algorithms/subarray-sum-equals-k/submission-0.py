from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        # prefix = [0, 1, 2, 3]

        seen = {} # contiguous sum -> frequency
        count = 0
        for p in prefix:
            if p - k in seen:
                count += seen[p - k]
            seen[p] = seen.get(p, 0) + 1

        return count
