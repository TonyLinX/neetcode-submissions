class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pac = set()
        atl = set()
        ROW = len(heights)
        COL = len(heights[0])

        
        def dfs(r: int, c:int, ocean: set,last_height: float):
            if r < 0 or c < 0 or r == ROW or c == COL or (r,c) in ocean:
                return
            
            if last_height > heights[r][c]:
                return

            ocean.add((r,c))
            dfs(r-1, c, ocean, heights[r][c])
            dfs(r+1, c, ocean, heights[r][c])
            dfs(r, c-1, ocean, heights[r][c])
            dfs(r, c+1, ocean, heights[r][c])

        for r in range(0, ROW):
            dfs(r, 0, pac, float("-INF"))
            dfs(r, COL-1, atl, float("-INF"))
        
        for c in range(0, COL):
            dfs(0, c, pac, float("-INF"))
            dfs(ROW-1, c, atl, float("-INF"))
        
        res = []

        for t in pac:
            if t in atl:
                res.append(t)

        return res


        