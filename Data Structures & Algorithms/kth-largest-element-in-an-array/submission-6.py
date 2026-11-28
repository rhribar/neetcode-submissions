import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        heap = []

        for num in nums:
            if len(heap) < k:
                # Still filling the heap.
                heapq.heappush(heap, num)

            elif num > heap[0]:
                # New value belongs in the top k.
                # Remove the smallest retained value and insert num.
                heapq.heapreplace(heap, num)

            # Otherwise num is not among the largest k, so ignore it.

        return heap[0]