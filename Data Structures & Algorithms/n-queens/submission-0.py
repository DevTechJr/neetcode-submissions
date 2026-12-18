class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        res = []

        board = [["."] * n for _ in range(n)]

        cols = set()
        posDiag = set()  # row + col
        negDiag = set()  # row - col

        def backtrack(row):

            # Successfully placed n queens
            if row == n:
                res.append(["".join(r) for r in board])
                return

            for col in range(n):

                # Check if position is under attack
                if (col in cols or
                    row + col in posDiag or
                    row - col in negDiag):
                    continue

                # Make choice
                board[row][col] = "Q"
                cols.add(col)
                posDiag.add(row + col)
                negDiag.add(row - col)

                # Explore next row
                backtrack(row + 1)

                # Undo choice (backtrack)
                board[row][col] = "."
                cols.remove(col)
                posDiag.remove(row + col)
                negDiag.remove(row - col)

        backtrack(0)

        return res