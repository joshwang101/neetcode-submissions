class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        # starting from border cells, run a dfs to find all paths from each ocean
        # if a coordinate exists in both pacific and atlantic sets, then a path exists from both oceans

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c, visited):
            visited.add((r, c))
            current_cell = heights[r][c]

            for row_change, col_change in directions:
                new_row = r + row_change
                new_col = c + col_change

                if (
                    0 <= new_row < ROWS and
                    0 <= new_col < COLS and
                    (new_row, new_col) not in visited and
                    heights[new_row][new_col] >= current_cell
                ):
                    dfs(new_row, new_col, visited)

        # pacific border
        for c in range(COLS):
            dfs(0, c, pacific)
            dfs(ROWS - 1, c, atlantic)

        # atlantic border
        for r in range(ROWS):
            dfs(r, 0, pacific)
            dfs(r, COLS - 1, atlantic)

        # inner join on the two sets
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pacific and (r, c) in atlantic:
                    res.append([r, c])

        return res