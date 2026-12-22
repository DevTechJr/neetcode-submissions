class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for op in operations:
            if op == "C":
                score.pop()
            elif op == "+":
                temp = 0
                try:
                    temp += score[-1]
                except:
                    temp += 0
                
                try:
                    temp += score[-2]
                except:
                    temp += 0
                score.append(temp)
            elif op == "D":
                temp = 0
                try:
                    temp += score[-1]
                except:
                    temp += 0
                score.append(2 * temp)
            else:
                score.append(int(op))
        return sum(score)