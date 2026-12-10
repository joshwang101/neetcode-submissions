class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
            
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        
        res, substring = [], ""

        def dfs(i, substring):
            if len(substring) == len(digits):
                res.append(substring)
                return
            
            letters = digitToChar[digits[i]]

            # include choice
            for letter in letters:
                substring += letter
                dfs(i + 1, substring)
                substring = substring[:-1] # backtrack
            
        dfs(0, "")
        return res
        
