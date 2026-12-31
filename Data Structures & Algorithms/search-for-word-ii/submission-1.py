class Trie:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = Trie()
        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = Trie()
                curr = curr.children[c]
            curr.word = word

        row,column = len(board),len(board[0])
        res = []

        def dfs(r,c,node):
            if (r<0 or c<0 or r>= row or c>= column or 
            board[r][c] not in node.children):
                return 
            
            ch = board[r][c]
            nex = node.children[ch]
            if nex.word:
                res.append(nex.word)
                nex.word = None
            
            board[r][c] = '#'
            dfs(r+1,c,nex)
            dfs(r-1,c,nex)
            dfs(r,c+1,nex)
            dfs(r,c-1,nex)
            board[r][c] = ch

            if not nex.children:
                del node.children[ch]

        
        for r in range(row):
            for c in range(column):
                dfs(r,c,root)
        return res
            
            

        