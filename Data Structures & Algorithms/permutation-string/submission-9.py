class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        window_count = [0] * 26
        k = len(s1)

        for i in range(k):
            s1_count[ord(s1[i]) - ord('a')] += 1

        for i in range(len(s2)):
            window_count[ord(s2[i]) - ord('a')] += 1

            if i >= k:
                window_count[ord(s2[i - k]) - ord('a')] -= 1

            if i >= k - 1 and s1_count == window_count:
                return True

        return False