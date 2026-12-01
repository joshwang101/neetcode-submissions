class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        seen = {}
        max_size = -float('inf')

        for i, letter in enumerate(s):
            if letter in seen:
                window_size = abs(i - seen[letter]) - 1
                max_size = max(max_size, window_size)
            else:
                seen[letter] = i
        if max_size == -float('inf'):
            return -1 
        return max_size
