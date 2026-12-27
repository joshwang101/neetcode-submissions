from collections import Counter, defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        freq = defaultdict(int)
        t_freq = dict(Counter(t))
        best_len, best_l = float('inf'), 0


        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1

            while all(freq[c] >= t_freq[c] for c in t_freq):
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l
                freq[s[l]] -= 1
                l += 1

        return "" if best_len == float('inf') else s[best_l:best_l + best_len]
