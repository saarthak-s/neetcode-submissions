class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row , column = len(board), len(board[0])
        def dfs(r,c,k):
            if k == len(word):
                return True
            if (r > row-1 or c > column-1 or r<0 or c<0 or board[r][c] != word[k]):
                return False
            
            val = board[r][c]
            board[r][c] = '#'

            found = (
            dfs(r-1,c,k+1) or
            dfs(r,c+1,k+1) or
            dfs(r+1,c,k+1) or
            dfs(r,c-1,k+1)
            )

            board[r][c] = val

            return found
        
        for r in range(row):
            for c in range(column):
                if dfs(r,c,0):
                    return True
        return False
        
        