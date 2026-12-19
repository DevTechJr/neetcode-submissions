class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = {}
        for ind in range(len(nums)-1, -1, -1):
            num = nums[ind]
            result = seen.get(num, False)
            if result == True:
                nums.pop(ind)
            else:
                seen[num] = True
        return len(nums)