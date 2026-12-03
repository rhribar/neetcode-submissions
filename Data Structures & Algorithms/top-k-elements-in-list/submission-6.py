class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []

        counter = Counter(nums)

        for num, frequency in counter.items():
            heapq.heappush(heap, (frequency, num))

            if len(heap) > k:
                heapq.heappop(heap)

        return [num for frequency, num in heap]