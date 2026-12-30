class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda interval: (interval[0], -interval[1]))

        remaining = 0
        furthest_end = float("-inf")

        for start, end in intervals:
            if end > furthest_end:
                remaining += 1
                furthest_end = end
            # Otherwise this interval is covered.

        return remaining