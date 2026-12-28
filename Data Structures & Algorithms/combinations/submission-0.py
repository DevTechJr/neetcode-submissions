class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = [n for n in range(1, n+1)]
        results = []

        def backtrack(start, path):
            if len(path) == k:
                results.append(path.copy())
                return
            
            for ind in range(start, len(nums)):
                path.append(nums[ind])
                backtrack(ind + 1, path)
                path.pop()
                
        backtrack(0, [])
        return results