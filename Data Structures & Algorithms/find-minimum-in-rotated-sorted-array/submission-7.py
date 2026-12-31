class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]

        while l <= r:
            mid = (l + r) // 2

            if nums[l] < nums[r]: # already been sorted
                res = min(res, nums[l])
                break

            res = min(res, nums[mid])
            if nums[l] <= nums[mid]: # left half sorted, min is right
                l = mid + 1
            else:
                r = mid - 1

        return res