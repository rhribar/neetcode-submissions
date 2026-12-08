class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        min_cost = [0] * (len(cost) + 1) # cost to reach position i

        for step in range(2, len(cost) + 1):
            one_step = min_cost[step - 1] + cost[step - 1]
            two_step = min_cost[step - 2] + cost[step - 2]

            min_cost[step] = min(one_step, two_step)

        return min_cost[-1]

