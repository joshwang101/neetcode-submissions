class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, path = [], []

        """
        Return all unique combinations number sum to target
        Each element may be chosen at most once, so increase index no duplicates
        """
        candidates.sort()
        print(candidates)

        def dfs(index, total):
            if total == target:
                res.append(path[:])
                return
            
            if total > target or index == len(candidates):
                return
            

            path.append(candidates[index])
            dfs(index + 1, total + candidates[index])

            # skip number
            path.pop()

            # after skipping number, skip all duplicates of that number
            while index + 1 < len(candidates) and candidates[index] == candidates[index + 1]:
                index += 1

            dfs(index + 1, total)
        
        dfs(0, 0)
        return res
