class Node:
    def __init__(self):
        self.children = {}
        self.isWord = False


class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            if c not in cur.children:
                cur.children[c] = Node()

            cur = cur.children[c]

        cur.isWord = True

    def search(self, word: str) -> bool:

        def dfs(node, index):

            if index == len(word):
                return node.isWord

            c = word[index]

            if c == '.':
                for child in node.children.values():
                    if dfs(child, index + 1):
                        return True
                return False

            if c not in node.children:
                return False

            return dfs(node.children[c], index + 1)

        return dfs(self.root, 0)