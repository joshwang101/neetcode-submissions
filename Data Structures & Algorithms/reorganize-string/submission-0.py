class Solution:
    def reorganizeString(self, s: str) -> str:
        """
        Create a frequency dictionary of s
        Check if the max freq <= total freq - 1
        Create some arrangement
        """
        
        freqs = dict(Counter(s))
        max_char = max(freqs, key=freqs.get)
        max_freq = freqs[max_char]
        total_freq = len(s) - max_freq  

        if not max_freq <= total_freq + 1:
            return ""
        else:
            # add the most frequent values first
            res = [""] * len(s)
            i = 0
            while freqs[max_char] > 0:
                res[i] = max_char
                freqs[max_char] -= 1
                i += 2
            
            for c in freqs:
                while freqs[c] > 0:
                    if i >= len(s):
                        i = 1
                    res[i] = c
                    freqs[c] -= 1
                    i += 2

            return "".join(res)