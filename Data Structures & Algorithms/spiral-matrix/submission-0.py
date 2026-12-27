from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        """
        r=0
        c=n-1
        r=n-1 (backwards)
        c=0 (backwards)
        r=1
        c=n-2
        r=n-2 (backwards)
        c=1 (backwards)
        """
        top, right, bottom, left = 0, len(matrix[0])-1, len(matrix)-1, 0
        res = []

        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1

            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1

            if top > bottom or left > right:
                break
            for c in reversed(range(left, right + 1)):
                res.append(matrix[bottom][c])
            bottom -= 1

            for r in reversed(range(top, bottom + 1)):
                res.append(matrix[r][left])
            left += 1

        return res
