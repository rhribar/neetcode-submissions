class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        
        starts = set()

        for path in paths:
            start = path[0]
            end = path[1]

            starts.add(start)

        for path in paths:
            start = path[0]
            end = path[1]

            if end not in starts:
                return end

        

