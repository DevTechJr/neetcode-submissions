class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        isles = 0
        adj = 0

        rows = len(grid)
        cols = len(grid[0])
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        def dfs(row, col):
            nonlocal isles, adj

            grid[row][col] = "#"
            isles += 1

            for dr, dc in dirs:
                nr = row + dr
                nc = col + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == 1:
                        adj += 1
                        dfs(nr, nc)
                    elif grid[nr][nc] == "#":
                        adj += 1

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    dfs(row, col)

        return (isles * 4) - (adj)