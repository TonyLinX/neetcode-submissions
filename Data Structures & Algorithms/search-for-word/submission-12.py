class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW = len(board)
        COL = len(board[0])
        n = len(word)
        def dfs(r: int, c:int, i: int)->bool:
            if i == n:
                return True
            if r < 0 or c < 0 or r == ROW or c == COL or board[r][c] == "#":
                return False
            if board[r][c] != word[i]:
                return False
            
            temp = board[r][c]
            board[r][c] = "#"

            res = (dfs(r-1, c, i+1) or
                    dfs(r+1, c, i+1) or
                    dfs(r, c-1, i+1) or
                    dfs(r, c+1, i+1))
            
            board[r][c] = temp

            return res


        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True

        return False
        

