class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        max_sum_at_i = [0] * len(nums)
        max_sum_at_i[0] = nums[0]
        max_sum_at_i[1] = max(nums[0], nums[1])

        for index in range(2, len(nums)):
            rob_this_house = max_sum_at_i[index - 2] + nums[index]
            dont_rob_this = max_sum_at_i[index - 1]
            max_sum_at_i[index] = max(rob_this_house, dont_rob_this)

        return max_sum_at_i[-1]