from collections import deque

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = True

    def search(self, word: str) -> bool:
        queue = deque()
        queue.append(self.root)

        index = 0
        while queue and index != len(word):
            c = word[index]
            for _ in range(len(queue)):
                curr = queue.popleft()
                if c == ".":
                    queue.extend(list(curr.children.values()))
                elif c in curr.children:
                    queue.append(curr.children[c])
            index += 1
        return any(node.word for node in queue)