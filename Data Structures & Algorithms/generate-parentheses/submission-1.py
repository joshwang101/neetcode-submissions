class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, path = [], []

        def dfs(numOpen, numClosed):
            if len(path) == n*2:
                res.append("".join(path))
                return
            
            # include (
            if numOpen < n:
                path.append("(")
                dfs(numOpen + 1, numClosed)
                path.pop()

            # include )
            if numClosed < numOpen:
                path.append(")")
                dfs(numOpen, numClosed + 1)
                path.pop()
        
        dfs(0, 0)
        return res
