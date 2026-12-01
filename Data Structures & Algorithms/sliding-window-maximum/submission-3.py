from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window_size = k
        res = []
        stack = deque()

        # shifting windows
        for r in range(len(nums)):
            while stack and nums[stack[-1]] < nums[r]:
                stack.pop()

            stack.append(r)
            
            l = r - k + 1
            if stack[0] < l:
                stack.popleft()
            
            if r >= k - 1:
                res.append(nums[stack[0]])

        return res



            



        