class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        curr_gas = 0
        start = 0

        for index in range(len(gas)):
            curr_gas += gas[index] - cost[index]

            if curr_gas < 0:
                start = index + 1
                curr_gas = 0

        return start