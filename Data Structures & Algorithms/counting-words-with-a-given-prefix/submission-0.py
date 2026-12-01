class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        n = len(words)
        for word in words:
            for i, c in enumerate(pref):
                if word[i] == c:
                    pass 
                else:
                    n -= 1
                    break
            
                
        return n