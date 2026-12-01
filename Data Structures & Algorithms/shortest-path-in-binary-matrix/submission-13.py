class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]
        visited = set()

        visited.add((0, 0))
        q.append((0, 0, 1))

        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        while q:
            r, c, length = q.popleft()

            if r == n - 1 and c == n - 1:
                return length 
                
            for r_change, c_change in directions:
                new_r = r + r_change
                new_c = c + c_change

                if (
                    0 <= new_r < n
                    and 0 <= new_c < n
                    and grid[new_r][new_c] == 0
                    and (new_r, new_c) not in visited
                ):
                    visited.add((new_r, new_c))
                    q.append((new_r, new_c, length + 1))


        return -1

                