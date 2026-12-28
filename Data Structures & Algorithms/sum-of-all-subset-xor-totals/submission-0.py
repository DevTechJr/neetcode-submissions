class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        results = 0

        def backtrack(start, total):
            nonlocal results
            results += total

            for ind in range(start, len(nums)):
            # take it
                backtrack(ind + 1, total ^ nums[ind])
        backtrack(0, 0)
        return results
