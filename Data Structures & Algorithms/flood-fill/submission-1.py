class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ROWS, COLS = len(image), len(image[0])
        starting_value = image[sr][sc]
        image[sr][sc] = color
        visited = set()
        q = deque()
        q.append([sr, sc])
        visited.add((sr, sc))

        directions = [[0, 1],[0, -1],[1, 0],[-1, 0]]

        while q:
            r, c = q.popleft()
            print(r, c)
            
            for row_change, col_change in directions:
                new_row, new_col = r + row_change, c + col_change

                if 0 <= new_row < ROWS and 0 <= new_col < COLS and image[new_row][new_col] == starting_value and (new_row, new_col) not in visited:
                    image[new_row][new_col] = color
                    q.append([new_row, new_col])
                    visited.add((r, c))
            
        return image

            