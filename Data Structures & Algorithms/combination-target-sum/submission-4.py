from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res, path = [], []

        def dfs(i):
            if sum(path) == target:
                res.append(path[:])
                return

            if i == len(candidates) or sum(path) > target:
                return

            # include the cur number again
            path.append(candidates[i])
            dfs(i)

            # skip number
            path.pop()
            dfs(i + 1)

        dfs(0)
        return res
