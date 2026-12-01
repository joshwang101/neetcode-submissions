class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mappings = {}
        mappings2 = {}

        for i in range(len(s)):
            if s[i] in mappings and mappings[s[i]] != t[i]:
                return False
            else:
                mappings[s[i]] = t[i]
            
            if t[i] in mappings2 and mappings2[t[i]] != s[i]:
                return False
            else:
                mappings2[t[i]] = s[i]
        
        return True
