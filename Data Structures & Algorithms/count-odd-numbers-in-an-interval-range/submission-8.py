class Solution:
    def countOdds(self, low: int, high: int) -> int:
        if low == high and low % 2 != 1:
            return 0
        return (high - low) // 2 + 1