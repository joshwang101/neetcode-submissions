class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        longest = 0

        # iterate through all the strings
        for i in range(1, len(strs)):
            compare = strs[i]
            j = 0
            # check whether prefix matches every string
            while j < len(prefix) and j < len(compare) and prefix[j] == compare[j]:
                j += 1
            
            prefix = prefix[:j]

            if prefix == "":
                return ""
        
        return prefix

