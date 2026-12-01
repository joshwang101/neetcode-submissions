class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, path = [],[]
        seen = [False] * len(nums)

        def dfs(depth):
            if depth == len(nums):
                res.append(path[:])
                return

            # add next number
            for index in range(len(nums)):
                if not seen[index]:
                    # add choice
                    path.append(nums[index])
                    seen[index] = True
                    dfs(depth + 1)

                    # remove choice
                    path.pop()
                    seen[index] = False
            
        dfs(0)
        return res

