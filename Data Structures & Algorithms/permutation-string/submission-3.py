class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        n = len(s1)

        # Create frequency table for s1
        freq_s1 = {}
        for ch in s1:
            if ch in freq_s1:
                freq_s1[ch] += 1
            else:
                freq_s1[ch] = 1

        for r in range(len(s2)):
            sub = s2[l:r+1]
            print(sub + " compared to " + s1)

            if len(sub) > n:
                l += 1
                sub = s2[l:r+1]

            freq_sub = {}
            for ch in sub:
                if ch in freq_sub:
                    freq_sub[ch] += 1
                else:
                    freq_sub[ch] = 1

            if freq_sub == freq_s1:
                print(sub + " is a permutation of " + s1)
                return True

        return False