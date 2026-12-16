class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROW = len(heights)
        COL = len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(r: int, c:int , ocean: set, pre_height: int) -> None:
            if r < 0 or c < 0 or r == ROW or c == COL:
                return
            if (r, c) in ocean:
                return
            if heights[r][c] < pre_height:
                return

            ocean.add((r,c))
            
            dfs(r-1, c, ocean, heights[r][c])
            dfs(r+1, c, ocean, heights[r][c])
            dfs(r, c-1, ocean, heights[r][c])
            dfs(r, c+1, ocean, heights[r][c])


        for i in range(COL):
            dfs(0, i, pacific, float("-INF")) # Pacific
            dfs(ROW-1, i, atlantic, float("-INF")) # Atlantic
        
        for i in range(ROW):
            dfs(i, 0, pacific, float("-INF")) # Pacific
            dfs(i, COL-1, atlantic, float("-INF")) # Pacific

        res = []
        for t in pacific:
            if t in atlantic:
                res.append(t)


        return res