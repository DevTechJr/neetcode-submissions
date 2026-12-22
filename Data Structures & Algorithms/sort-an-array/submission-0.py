import heapq

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        res = [num for num in nums]
        heapq.heapify(res)
        for i in range(len(nums)):
            nums[i] = heapq.heappop(res)
        print(nums)
        return nums