class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # set = ()
        res = 0
        ROW = len(grid)
        COL = len(grid[0])

        def dfs(row:int , col:int) -> None:
            if row < 0 or col < 0 or row >= ROW or col >= COL:
                return
            if grid[row][col] in ("0", "x"):
                return
            
            grid[row][col] = "x"

            # 上右下左:
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row + 1, col)
            dfs(row, col - 1)


        for i in range(0, ROW):
            for j in range(0, COL):
                if grid[i][j] not in ["0", "x"]:
                    dfs(i, j)
                    res += 1
        
        return res
    
        