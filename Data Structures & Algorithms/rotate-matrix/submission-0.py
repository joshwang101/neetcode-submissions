class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])

        for r in range(ROWS // 2):
            temp = matrix[r]
            matrix[r] = matrix[ROWS - r - 1]
            matrix[ROWS - r - 1] = temp

        for r in range(ROWS):
            for c in range(r + 1, COLS):
                if r != c:
                    print("swap occuring at:" + str(r) + str(c))
                    temp = matrix[r][c]
                    matrix[r][c] = matrix[c][r]
                    matrix[c][r] = temp

        