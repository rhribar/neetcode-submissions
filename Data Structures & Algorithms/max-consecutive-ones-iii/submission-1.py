class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        max_conseq = 0
        current_window = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                current_window += 1

            while current_window > k:
                if nums[left] == 0:
                    current_window -= 1

                left += 1
            
            current_length = right - left + 1
            max_conseq = max(current_length, max_conseq)

        return max_conseq    