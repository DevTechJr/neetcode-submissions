class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for ind in range(len(temperatures)):
            cur = temperatures[ind]
            while stack and len(stack) > 0 and cur > temperatures[stack[-1]]:
                old_ind = stack.pop()
                result[old_ind] = ind - old_ind

            stack.append(ind)

        return result