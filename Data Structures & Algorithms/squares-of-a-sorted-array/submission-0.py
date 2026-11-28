class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)

        left = 0
        right = len(nums) - 1

        write_pointer = right

        while left <= right:
            if abs(nums[left]) < abs(nums[right]):
                result[write_pointer] = nums[right] * nums[right]
                right -= 1
                write_pointer -= 1
            else:
                result[write_pointer] = nums[left] * nums[left]
                left += 1
                write_pointer -= 1

        return result
