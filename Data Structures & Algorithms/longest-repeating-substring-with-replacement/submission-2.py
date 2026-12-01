class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        longest = 0
        most_freq = 0
        l = 0
        for r in range (len(s)):
            counts[s[r]] = counts.get(s[r], 0) + 1
            most_freq = max(counts[s[r]], most_freq)

            while (r - l + 1) - most_freq > k:
                counts[s[l]] -= 1
                l += 1

            longest = max(longest, r - l + 1)

        return longest

