class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]
        
        max_sum_at_i = [0, 0] * len(nums)
        max_sum_at_i[0] = nums[0]
        max_sum_at_i[1] = max(nums[0], nums[1])

        for index in range(2, len(nums)):
            if_rob = max_sum_at_i[index - 2] + nums[index]
            if_not_rob = max_sum_at_i[index - 1]

            max_sum_at_i[index] = max(if_rob, if_not_rob)

        return max(max_sum_at_i)