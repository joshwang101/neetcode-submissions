from typing import List


"""
l = 4, m = 7, r = 2 (target = 5)
"""
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1


        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            """
            3 cases:
            no pivot
            pivot in left half
            pivot in right half
            """
            if nums[l] <= nums[mid]: # left half is sorted
                if nums[l] <= target < nums[mid]:
                    r = mid
                else:
                    l = mid + 1
            else: # right half is sorted
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid

        return -1
        