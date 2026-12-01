class Solution:
    def findMin(self, nums: List[int]) -> int:
        # we need to find when a value is less than the preceding one, that value is the one we are looking for
        l, r = 0, len(nums) - 1
        smallest = nums[0]

        while l <= r:
            m = (l + r) // 2
            if nums[m] < nums[r]:
                print("min in left side")
                r = m
            else:
                print("min in right side")
                l = m + 1
            if nums[m] < smallest:
                smallest = nums[m]

        return smallest
