class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        """

        """

        ROW = len(board)
        COL = len(board[0])

        def dfs(row: int, col: int, curr: int) -> bool:
            nonlocal word, board, ROW, COL

            if curr == len(word):
                return True

            if row < 0 or col < 0 or row == ROW or col == COL or board[row][col] == "x":
                return False
            
            if board[row][col] != word[curr]:
                return False
                
            # 遞迴 (上右下左)
            temp = board[row][col]
            board[row][col] = "x"

            res = ( dfs(row - 1, col, curr+1) or
              dfs(row, col + 1, curr+1) or
              dfs(row + 1, col, curr+1) or
              dfs(row, col - 1, curr+1)
            )
            
            board[row][col] = temp

            return res



        for row in range(0, ROW):
            for col in range(0, COL):
                if dfs(row, col, 0):
                    return True

        
        return False