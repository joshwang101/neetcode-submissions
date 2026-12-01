class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = nums[0], nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            print("slow=" + str(slow), "fast=" + str(fast))

            if slow == fast:
                break
        print("phase 2")
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
            print("slow=" + str(slow), "fast=" + str(fast))
        return slow