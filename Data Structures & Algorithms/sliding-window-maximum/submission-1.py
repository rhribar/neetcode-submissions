from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        window = deque()  # indices; values decrease from front to back

        for right, value in enumerate(nums):
            # Remove indices outside the window.
            while window and window[0] <= right - k:
                window.popleft()

            # Remove smaller values; they can never become maximum.
            while window and nums[window[-1]] <= value:
                window.pop()

            window.append(right)

            # The front is the maximum once the window reaches size k.
            if right >= k - 1:
                result.append(nums[window[0]])

        return result