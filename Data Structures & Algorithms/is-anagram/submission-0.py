class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # turn into frequency hashmap
        # compare the hashmap over the string
        freq_dict = dict()
        if len(s) != len(t):
            return False
        
        for char in s:
            if char not in freq_dict.keys():
                freq_dict[char] = 1
            else:
                freq_dict[char] += 1

        for char in t:
            if char in freq_dict.keys():
                if freq_dict[char] == 0:
                    return False
                freq_dict[char] -= 1
            elif char not in freq_dict.keys():
                return False
            else: 
                return False
        
        return True