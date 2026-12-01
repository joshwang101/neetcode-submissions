class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_count = [0] * 26
        s2_count = [0] * 26
        if len(s1) > len(s2):
            return False

        # count frequencies for string1 and string2
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            s2_count[ord(s2[i]) - ord('a')] += 1

        # first check
        if s1_count == s2_count:
            return True

        l = 0
        r = len(s1)
        while r < len(s2):
            s2_count[ord(s2[l]) - ord('a')] -= 1
            s2_count[ord(s2[r]) - ord('a')] += 1

            if s1_count == s2_count:
                return True

            l += 1
            r += 1
        
        return False
