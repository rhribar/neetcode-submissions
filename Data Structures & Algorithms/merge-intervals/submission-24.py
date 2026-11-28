class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort(key=lambda interval: interval[0])

        result = []

        current_start = intervals[0][0]
        current_end = intervals[0][1]

        for next_start, next_end in intervals[1:]:
            if next_start <= current_end:
                # The intervals overlap, so extend the active interval.
                current_end = max(current_end, next_end)
            else:
                # The active interval is complete.
                result.append([current_start, current_end])

                # Begin a new active interval.
                current_start = next_start
                current_end = next_end

        # The loop only appends when it encounters a gap, so save the final one.
        result.append([current_start, current_end])

        return result