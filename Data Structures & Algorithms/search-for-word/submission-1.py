from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()

        def dfs(index: int, row: int, col: int) -> bool:
            if index == len(word):
                return True

            if row < 0 or col < 0 or row == len(board) or col == len(board[0]):
                return False

            if board[row][col] != word[index] or (row, col) in visited:
                return False

            visited.add((row, col))

            found = (
                dfs(index + 1, row + 1, col) or
                dfs(index + 1, row - 1, col) or
                dfs(index + 1, row, col + 1) or
                dfs(index + 1, row, col - 1)
            )

            visited.remove((row, col))
            return found

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(0, row, col):
                    return True

        return False