class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL = len(board), len(board[0])
        n = len(word)

        def dfs(r: int, c: int, i: int) -> bool:
            if i == n:
                return True
            if r == ROW or c == COL or r < 0 or c < 0:
                return False

            if board[r][c] != word[i]:
                return False

            temp = board[r][c]
            board[r][c] = "#"
            
            res = ( dfs(r-1, c, i + 1) or 
                    dfs(r+1, c, i + 1) or 
                    dfs(r, c-1, i + 1) or 
                    dfs(r, c+1, i + 1))

            board[r][c] = temp
            
            return res

        for r in range(ROW):
            for c in range(COL):
                if dfs(r,c, 0):
                    return True
        
        return False