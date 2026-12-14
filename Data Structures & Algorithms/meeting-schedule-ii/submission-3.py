"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key = lambda i: i.start)
        rooms = []
        for meeting in intervals:
            if rooms and meeting.start >= rooms[0]:
                heapq.heappop(rooms)
            heapq.heappush(rooms, meeting.end)
        
        return len(rooms)
