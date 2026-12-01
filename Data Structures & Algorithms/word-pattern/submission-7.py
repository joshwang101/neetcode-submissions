class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        mappings = {}
        s_list = s.split(" ")

        if len(s_list) != len(pattern):
            return False

        for i, letter in enumerate(pattern):
            print(mappings)
            word = s_list[i]

            if letter not in mappings:
                if word in mappings.values():
                    return False
                mappings[letter] = word
            else:
                if mappings[letter] != word:
                    return False
        
        return True

            
