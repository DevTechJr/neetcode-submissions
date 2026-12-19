class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        maj = {}

        for num in nums:
            maj[num] = maj.get(num, 0) + 1

        max_ = nums[0]

        for key in maj:
            if maj[key] > maj[max_]:
                max_ = key

        return max_