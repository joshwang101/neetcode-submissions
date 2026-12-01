class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # iterate a window through the string
        # keep track of frequency map of that window and compare it to t's
        # also keep track of the minimum length of each substring

        l, r = 0, 0
        freq_t = dict(Counter(t))
        freq_w = {}
        min_window = ""
        min_length = float("inf")

        while r < len(s):
            # update the window's frequency map
            freq_w[s[r]] = freq_w.get(s[r], 0) + 1

            # check if window's frequency map fits the target's frequency map
            while all(freq_w.get(c, 0) >= freq_t[c] for c in freq_t):

                # if it does, track the length
                if r - l + 1 < min_length:
                    min_length = r - l + 1
                    min_window = s[l:r+1]

                # increment l to try to find a smaller window
                freq_w[s[l]] -= 1
                if freq_w[s[l]] == 0:
                    del freq_w[s[l]]
                l += 1

            r += 1
        
        return min_window
            
                    

            


                

