class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        outs = []
        intervals.sort()
        newInterval = intervals[0]
        for i in range(1, len(intervals)):
            if intervals[i][0] > newInterval[-1]:
                outs.append(newInterval)
                newInterval = intervals[i]
            elif intervals[i][0] <= newInterval[-1]:
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[-1], intervals[i][-1])]
        outs.append(newInterval)
        return outs
                    