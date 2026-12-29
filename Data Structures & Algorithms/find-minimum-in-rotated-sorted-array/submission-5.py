class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2

            if nums[l] <= nums[mid] <= nums[r]:
                return nums[l]
            elif nums[l] <= nums[mid]: # left sorted, right contains pivot
                l = mid + 1
            else: # right sorted, left contains pivot
                r = mid
            
        return nums[l]
