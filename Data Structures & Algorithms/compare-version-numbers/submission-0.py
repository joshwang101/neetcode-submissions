class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        i = j = 0
        while i < len(version1) or j < len(version2):
            n1 = n2 = 0
            while i < len(version1) and version1[i] != ".":
                n1 = n1*10 + (int(version1[i]))
                i += 1
            while j < len(version2) and version2[j] != ".":
                n2 = n2*10 + (int(version2[j]))
                j += 1

            if n1 < n2:
                return -1
            elif n1 > n2:
                return 1

            i += 1
            j += 1

        return 0
