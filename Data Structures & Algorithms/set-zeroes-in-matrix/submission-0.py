from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        first_col_zero = False

        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    if col == 0:
                        first_col_zero = True
                    else:
                        matrix[0][col] = 0


        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        if matrix[0][0] == 0:
            for c in range(len(matrix[0])):
                matrix[0][c] = 0

        if first_col_zero:
            for r in range(len(matrix)):
                matrix[r][0] = 0
