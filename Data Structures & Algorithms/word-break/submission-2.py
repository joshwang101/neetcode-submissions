class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def dfs(i): 
            if i == len(s): return True
            if i in memo: return memo[i]
            
            for w in wordDict: # check if every word can work
                if s[i:i + len(w)] == w and dfs(i + len(w)):
                    memo[i] = True
                    return True
                    
            memo[i] = False
            return False
        
        return dfs(0)
            
            

