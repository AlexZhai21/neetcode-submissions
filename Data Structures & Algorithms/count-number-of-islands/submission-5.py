class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        dirs = [(1, 0), (0, 1), (0,-1), (-1, 0)]
        height = len(grid)
        width = len(grid[0])



        def bfs(x, y):
            queue = deque([(x, y)])
            while queue:
                top = queue.popleft()
                if top in seen:
                    continue
                seen.add(top)
                for d in dirs:
                    if top[0] + d[0] >= 0 and top[0] + d[0] < height and top[1] + d[1] >= 0 and top[1] + d[1] < width:
                        if grid[top[0]+d[0]][top[1] + d[1]] == "1":
                            queue.append((top[0] + d[0], top[1] + d[1]))
        ans = 0
        for x in range(height):
            for y in range(width):
                if (x, y) not in seen and grid[x][y] == "1":
                    bfs(x, y)
    
                    ans += 1
        return ans





        
        