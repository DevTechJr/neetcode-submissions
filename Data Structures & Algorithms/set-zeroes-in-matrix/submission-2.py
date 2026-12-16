class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        rows = set()
        cols = set()

        row_count = len(matrix)
        col_count = len(matrix[0])

        for row in range(row_count):
            for col in range(col_count):
                if matrix[row][col] == 0:
                    rows.add(row)
                    cols.add(col)
        
        
        for row in range(row_count):
            for col in range(col_count):
                if row in rows:
                    matrix[row][col] = 0
                if col in cols:
                    matrix[row][col] = 0
        
        

