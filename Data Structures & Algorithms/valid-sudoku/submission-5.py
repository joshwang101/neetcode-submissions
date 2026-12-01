class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        boxes = defaultdict(set)

        for row in range(9):
            for col in range(9):
                entry = board[row][col]
                if entry == ".":
                    continue
                if (entry in cols[col]) or (entry in rows[row]):
                    return False
                cols[col].add(entry)
                rows[row].add(entry)

                if entry in boxes[(row // 3, col // 3)]:
                    return False
                boxes[(row // 3, col // 3)].add(entry)
        return True
                