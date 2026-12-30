class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_num = [0] * len(nums)
        
        max_num[0] = nums[0]

        for index in range(1, len(nums)):
            start_new = nums[index]
            extend_previous = max_num[index - 1] + nums[index]

            max_num[index] = max(start_new, extend_previous)

        return max(max_num)
            