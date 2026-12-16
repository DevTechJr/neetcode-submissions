class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        result = []

        while top <= bottom and left <= right:

            # 1. Left -> Right (top row)
            for c in range(left, right + 1):
                result.append(matrix[top][c])
            top += 1

            # 2. Top -> Bottom (right column)
            for r in range(top, bottom + 1):
                result.append(matrix[r][right])
            right -= 1

            # 3. Right -> Left (bottom row)
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    result.append(matrix[bottom][c])
                bottom -= 1

            # 4. Bottom -> Top (left column)
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    result.append(matrix[r][left])
                left += 1

        return result