class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        count = 0
        prev = intervals[0]

        for cur in intervals[1:]:
            if cur[0] < prev[1]:
                count += 1
                prev = cur if cur[1] < prev[1] else prev
            else:
                prev = cur

        return count

