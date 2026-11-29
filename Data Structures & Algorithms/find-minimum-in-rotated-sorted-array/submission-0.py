class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            middle = (left + right) // 2

            if nums[middle] > nums[right]:
                # Minimum must be strictly after middle.
                left = middle + 1
            else:
                # Middle could itself be the minimum.
                right = middle

        return nums[left]