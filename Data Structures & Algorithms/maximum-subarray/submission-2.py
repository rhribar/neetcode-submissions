class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        max_num = [0] * len(nums)

        max_num[0] = nums[0]

        for index in range(1, len(nums)):
            start_new_subarray = nums[index]

            extend_this_subarray = max_num[index - 1] + nums[index]

            max_num[index] = max(start_new_subarray, extend_this_subarray)

        return max(max_num)



        """class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for index in range(1, len(prices)):
            min_price = min(min_price, prices[index])
            max_profit = max(max_profit, prices[index] - min_price)

        return max_profit"""
