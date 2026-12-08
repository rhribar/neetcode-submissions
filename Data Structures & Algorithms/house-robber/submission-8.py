class Solution:
    def rob(self, nums: List[int]) -> int:

        max_cost = [0, 0]

        for money in nums:
            if_skip = max_cost[-1]
            if_rob = max_cost[-2] + money
            amnt = max(if_skip, if_rob)
            max_cost.append(amnt)

        return max_cost[-1]
        