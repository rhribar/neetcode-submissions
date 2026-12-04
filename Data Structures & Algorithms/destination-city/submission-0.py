class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        starts = set()

        for start, end in paths:
            starts.add(start)

        for start, end in paths:
            if end not in starts:
                return end

