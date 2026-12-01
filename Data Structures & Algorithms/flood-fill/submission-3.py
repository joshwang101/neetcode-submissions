class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ROWS, COLS = len(image), len(image[0])
        starting_value = image[sr][sc]
        if starting_value == color:
            return image

        image[sr][sc] = color
        q = deque()
        q.append([sr, sc])

        directions = [[0, 1],[0, -1],[1, 0],[-1, 0]]

        while q:
            r, c = q.popleft()

            for row_change, col_change in directions:
                new_row, new_col = r + row_change, c + col_change

                if 0 <= new_row < ROWS and 0 <= new_col < COLS and image[new_row][new_col] == starting_value:
                    image[new_row][new_col] = color
                    q.append([new_row, new_col])
            
        return image

            