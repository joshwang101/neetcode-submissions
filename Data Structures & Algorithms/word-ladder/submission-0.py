from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList = set(wordList)

        # For each word, we try replacing each character with all 26 letters. If the resulting word exists in our word set, it is a valid neighbor.
        q = deque() # word, transformations_done
        q.append([beginWord, 1])
        visited = {beginWord}
        while q:
            word, transformations = q.popleft()

            if word == endWord:
                return transformations

            for i in range(len(word)):
                for letter in "abcdefghijklmnopqrstuvwxyz":
                    new_word = word[:i] + letter + word[i+1:]
                    if new_word not in visited and new_word in wordList:
                        visited.add(new_word)
                        q.append((new_word, transformations + 1))
            
        return 0
            

                        

            
        