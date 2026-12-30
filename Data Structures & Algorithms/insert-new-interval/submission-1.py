class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        res = []
        index = 0
        new_start, new_end = newInterval

        while index < len(intervals) and intervals[index][1] < new_start:
            res.append(intervals[index])
            index += 1

        while index < len(intervals) and intervals[index][0] <= new_end:
            new_start = min(new_start, intervals[index][0])
            new_end = max(new_end, intervals[index][1])
            index += 1

        res.append([new_start, new_end])
        res.extend(intervals[index:])

        return res



        """result = []
        index = 0
        new_start, new_end = newInterval

        # Intervals completely before the new interval.
        while (
            index < len(intervals)
            and intervals[index][1] < new_start
        ):
            result.append(intervals[index])
            index += 1

        # Merge overlapping intervals.
        while (
            index < len(intervals)
            and intervals[index][0] <= new_end
        ):
            new_start = min(new_start, intervals[index][0])
            new_end = max(new_end, intervals[index][1])
            index += 1

        result.append([new_start, new_end])

        # Intervals completely after the merged interval.
        result.extend(intervals[index:])

        return result"""