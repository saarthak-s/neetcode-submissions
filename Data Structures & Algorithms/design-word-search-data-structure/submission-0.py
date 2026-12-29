class Trie:
    def __init__(self):
        self.children = {}
        self.ends = False

class WordDictionary:

    def __init__(self):
        self.root = Trie()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = Trie()
            curr = curr.children[c]
        curr.ends = True
        
    def search(self, word: str) -> bool:
        def dfs(j,node):
            if j == len(word):
                return node.ends

            c = word[j]
            if c == '.':
                for child in node.children:
                    if dfs(j+1,node.children[child]):
                        return True
                return False

            if c not in node.children:
                return False

            return dfs(j + 1, node.children[c])

        return dfs(0,self.root)
        
