class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0] * len(temperatures)
        stack = []
        pos = 0
        for temp in temperatures:
            while len(stack) > 0 and temp > temperatures[stack[-1]]:
                results[stack[-1]] = pos - stack[-1]
                stack.pop()
            stack.append(pos)
            pos+=1
        return results