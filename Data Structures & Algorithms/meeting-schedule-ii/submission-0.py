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

        intervals.sort(key=lambda interval: interval.start)

        ending_times = []

        for meeting in intervals:
            if ending_times and ending_times[0] <= meeting.start:
                heapq.heappop(ending_times)

            heapq.heappush(ending_times, meeting.end)

        return len(ending_times)


        """ 
        if not intervals:
            return 0

        intervals.sort(key=lambda interval: interval[0])
        ending_times = []

        for start, end in intervals:
            # Reuse the room whose meeting ends earliest.
            if ending_times and ending_times[0] <= start:
                heapq.heappop(ending_times)

            # This meeting now occupies a room.
            heapq.heappush(ending_times, end)

        return len(ending_times)
        """