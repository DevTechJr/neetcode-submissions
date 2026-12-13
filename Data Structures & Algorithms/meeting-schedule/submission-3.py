"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda i: i.start)
        for i in intervals:
            print(i.start, i.end)
        if intervals == []:
            return True
        newInterval = intervals[0]
        for cur in intervals[1:]:
            if cur.start < newInterval.end:
                return False
            newInterval = cur
        
        return True