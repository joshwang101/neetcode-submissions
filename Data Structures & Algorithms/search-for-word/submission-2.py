class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def dfs(i, r, c):
            if i == len(word):
                return True
            
            # checking valid bounds
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] == "#" or board[r][c] != word[i]:
                return False
            
            temp = board[r][c]
            board[r][c] = "#"
            res = dfs(i + 1, r - 1, c) or dfs(i + 1, r + 1, c) or dfs(i + 1, r, c+1) or dfs(i + 1, r, c-1)
            board[r][c] = temp # backtrack
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(0, r, c):
                    return True
        
        return False


            
            