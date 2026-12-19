class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        counter = 0
        og_len = len(nums)
        temp = []
        for ind in range(len(nums)):
            if nums[ind] == val:
                counter += 1
                temp.append(ind)

        for ind in reversed(temp):
            nums.pop(ind)
        print(nums)
        print(og_len - counter)
        return len(nums)