class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)

        heapq.heapify(heap)

        while len(heap) > 1:
            biggest = -heapq.heappop(heap)
            second = -heapq.heappop(heap)

            delta = biggest - second

            if delta > 0:
                heapq.heappush(heap, -delta)

        return -heap[0] if len(heap) != 0 else 0
