class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end_of_word = True

    def search(self, word: str) -> bool:
        q = deque([(self.root, 0)])
        while q:
            node, i = q.popleft()

            if i == len(word):
                if node.end_of_word:
                    return True
                continue
            
            if word[i] == ".":
                for child in node.children.values():
                    q.append((child, i + 1))
            elif word[i] in node.children:
                q.append((node.children[word[i]], i + 1))

        return False