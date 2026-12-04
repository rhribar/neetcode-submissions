class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        
        ends = set()

        # what do i do with n

        for start_edge, end_edge in edges:
            ends.add(end_edge)

        res = []

        for vertex_index in range(n):
            if vertex_index not in ends:
                res.append(vertex_index)

        return res
