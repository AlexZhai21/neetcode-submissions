class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        dirs = [(1, 0), (0, 1), (0,-1), (-1, 0)]
        height = len(grid)
        width = len(grid[0])

        def dfs(x, y):
            if grid[x][y]  == "0":
                return
            grid[x][y] = "0"
            for d in dirs:
                next_x = x + d[0]
                next_y = y + d[1]
                if next_x >= 0 and next_x < height and next_y >= 0 and next_y < width:
                    dfs(next_x, next_y)
            
        ans = 0
        for x in range(height):
            for y in range(width):
                if grid[x][y] == "1":
                    dfs(x, y)
    
                    ans += 1
        return ans





        
        