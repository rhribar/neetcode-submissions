class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        heap = []

        counter = Counter(nums)

        for num, times in counter.items():
            heapq.heappush(heap, (-times, num))


        res = []

        for count in range(k):
            times, num = heapq.heappop(heap)

            res.append(num)

        return res
