class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)

        for index, number in enumerate(nums):
            missing ^= index ^ number

        return missing