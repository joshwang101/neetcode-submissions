from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def dfs(index):
            if index == len(s):
                res.append(path[:])
                return

            for end in range(index, len(s)):
                sub = s[index:end + 1]
                if sub == sub[::-1]:
                    path.append(sub)
                    dfs(end + 1)
                    path.pop()

        dfs(0)
        return res