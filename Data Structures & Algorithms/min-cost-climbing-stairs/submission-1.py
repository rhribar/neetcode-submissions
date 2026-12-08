class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # base cases?
        # start at 1 or 2, both have cost of 0
        # need dp at each point, a rolling dp

        min_cost = [0] * (len(cost) + 1)

        for index in range(2, len(cost) + 1):
            one_step = min_cost[index - 1] + cost[index - 1] # we did one step to get to here
            two_step = min_cost[index - 2] + cost[index - 2] # we did two steps to get to here, rolling cost + prev cost step

            min_cost[index] = min(one_step, two_step)


        return min_cost[-1]




