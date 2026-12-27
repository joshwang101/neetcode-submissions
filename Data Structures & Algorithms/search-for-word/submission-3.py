from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        visited = set()

        def dfs(r, c, i):
            if i == len(word):
                return True

            visited.add((r, c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or (nr, nc) in visited or word[i] != board[nr][nc]:
                    continue

                if dfs(nr, nc, i + 1):
                    return True

            visited.remove((r, c))
            return False


        for r in range(ROWS):
            for c in range(COLS):
                if word[0] == board[r][c]:
                    if dfs(r, c, 1):
                        return True
        return False
