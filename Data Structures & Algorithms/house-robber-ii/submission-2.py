class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses):
            if len(houses) == 1:
                return houses[0]

            max_sum_at_i = [0] * len(houses)
            max_sum_at_i[0] = houses[0]
            max_sum_at_i[1] = max(houses[0], houses[1])

            for index in range(2, len(houses)):
                rob_this_house = max_sum_at_i[index - 2] + houses[index]
                dont_rob_this = max_sum_at_i[index - 1]

                max_sum_at_i[index] = max(rob_this_house, dont_rob_this)

            return max_sum_at_i[-1]

        without_first = rob_linear(nums[1:])
        without_last = rob_linear(nums[:-1])

        return max(without_first, without_last)