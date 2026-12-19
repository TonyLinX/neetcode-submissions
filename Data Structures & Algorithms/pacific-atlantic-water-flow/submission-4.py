class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pacific = set()
        atlantic = set()
        ROW, COL = len(heights), len(heights[0])

        def dfs(r: int, c:int, ocean: set(), pre_height: int):
            if r < 0 or c < 0 or r == ROW or c == COL:
                return

            if (r,c) in ocean or pre_height > heights[r][c]:
                return
            
            ocean.add((r,c))

            # 上下左右
            dfs(r-1, c, ocean, heights[r][c])
            dfs(r+1, c, ocean, heights[r][c])
            dfs(r, c-1, ocean, heights[r][c])
            dfs(r, c+1, ocean, heights[r][c])
        
        for c in range(COL):
            dfs(0, c, pacific, float("-INF"))
            dfs(ROW-1, c, atlantic, float("-INF"))
        
        for r in range(ROW):
            dfs(r, 0, pacific, float("-INF"))
            dfs(r, COL-1, atlantic, float("-INF"))

        res = []
        for t in pacific:
            if t in atlantic:
                res.append(t)
        

        return res


