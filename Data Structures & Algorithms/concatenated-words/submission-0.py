class Solution:
    def findAllConcatenatedWordsInADict(self, words: List[str]) -> List[str]:
        res = []
        wordSet = set(words)

        for word in words:
            memo = {}                 # fresh memo for each word
            wordSet.remove(word)      # word can't use itself

            def dfs(i):
                if i == len(word):
                    return True
                if i in memo:
                    return memo[i]

                for j in range(i + 1, len(word) + 1):
                    if word[i:j] in wordSet:
                        if dfs(j):
                            return True

                memo[i] = False
                return False

            if dfs(0):
                res.append(word)
            wordSet.add(word)         # put it back for the other words

        return res