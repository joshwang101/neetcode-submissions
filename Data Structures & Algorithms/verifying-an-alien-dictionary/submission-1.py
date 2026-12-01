class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        value = {}
        for i, c in enumerate(order):
            value[c] = i + 1
        
        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            for j in range(len(word1)):
                if j == len(word2):
                    return False
                if value[word1[j]] > value[word2[j]]:
                    return False

                if word1[j] == word2[j]:
                    continue
                elif word1[j] < word2[j]:
                    break

                

                break

        return True
