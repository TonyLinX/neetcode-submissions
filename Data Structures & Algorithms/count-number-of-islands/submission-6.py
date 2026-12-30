class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        ROW, COL = len(grid), len(grid[0])
        
        def dfs(r:int , c:int):
            if r == ROW or c == COL or r < 0 or c < 0:
                return

            if grid[r][c] in ["0", "#"]:
                return

            grid[r][c] = "#"
            
            dfs(r-1, c)
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r, c+1)


        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == "1":
                    dfs(r,c)
                    res += 1
        

        return res