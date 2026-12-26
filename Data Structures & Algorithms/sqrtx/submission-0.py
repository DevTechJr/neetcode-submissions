class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        while left <= right:
            mid = left +((right - left) // 2)
            temp = mid ** 2
            if temp == x:
                return mid
            elif temp <= x:
                left = mid +1
            else:
                right = mid -1
        return right
