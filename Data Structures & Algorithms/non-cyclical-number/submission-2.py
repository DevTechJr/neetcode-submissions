class Solution:
    def isHappy(self, n: int) -> bool:
        map_dict = set()
        cur = n

        while True:
            if cur in map_dict:
                return False

            map_dict.add(cur)

            sum_ = 0
            for num in str(cur):
                sum_ += int(num) ** 2

            if sum_ == 1:
                return True

            cur = sum_

        return False