class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, path = [], []

        """
        Return all unique combinations number sum to target
        Each element may be chosen at most once, so increase index no duplicates
        """

        candidates = sorted(candidates)

        def dfs(index, total):
            if total == target:
                res.append(path[:])
                return
            if total > target or index == len(candidates):
                return
            
            # need to check every other element
            for j in range(index, len(candidates)):
                if j > index and candidates[j] == candidates[j - 1]:
                    continue

                path.append(candidates[j])
                dfs(j + 1, total + candidates[j])
                path.pop()
                

        dfs(0, 0)
        return res

