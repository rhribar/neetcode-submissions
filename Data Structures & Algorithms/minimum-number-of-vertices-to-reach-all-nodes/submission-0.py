class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        
        starts = set()
        ends = set()

        # what do i do with n

        for start_edge, end_edge in edges:
            starts.add(start_edge)
            ends.add(end_edge)

        res = []

        for vertex_index in range(n):
            if vertex_index not in ends:
                res.append(vertex_index)

        return res
