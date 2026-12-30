class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        running_sum = nums[0]
        max_sum = nums[0]

        for index in range(1, len(nums)):
            extend_this_array = running_sum + nums[index]
            start_new = nums[index]
            running_sum = max(start_new, extend_this_array)

            max_sum = max(max_sum, running_sum)

        return max_sum