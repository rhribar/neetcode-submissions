class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        # (distance, list of coordinates)

        # max heap!
        for point in points:
            distance = math.sqrt(math.pow((point[0] - 0), 2) + math.pow((point[1] - 0), 2))

            heapq.heappush(max_heap, (-distance, point))

        while len(max_heap) > k:
            heapq.heappop(max_heap)

        results = []

        for heap_el in max_heap:
            results.append(heap_el[1])

        return results
