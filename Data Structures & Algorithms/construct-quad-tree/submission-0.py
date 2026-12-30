class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def dfs(row, col, size):
            # Check whether this square is uniform
            first = grid[row][col]
            same = True

            for r in range(row, row + size):
                for c in range(col, col + size):
                    if grid[r][c] != first:
                        same = False
                        break
                if not same:
                    break

            # Base case: uniform square
            if same:
                return Node(bool(first), True)

            # Otherwise, split into 4 quadrants
            half = size // 2

            topLeft = dfs(row, col, half)
            topRight = dfs(row, col + half, half)
            bottomLeft = dfs(row + half, col, half)
            bottomRight = dfs(row + half, col + half, half)

            return Node(
                False, False,
                topLeft, topRight,
                bottomLeft, bottomRight
            )

        return dfs(0, 0, len(grid))