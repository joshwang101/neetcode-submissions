class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        delimiter = "/"
        for s in strs:
            num = len(s)
            res += str(num)
            res += delimiter
            res += s
        print(res)
        return res
        

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        length_of_word = 0

        while i < len(s):
            j = i

            while s[j] != "/":
                j += 1
            
            length_of_word = int(s[i:j])

            word = s[j+1: j + length_of_word + 1]
            res.append(word)

            i = j + length_of_word + 1

        return res

