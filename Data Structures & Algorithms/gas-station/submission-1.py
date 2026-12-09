class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        current_gas = 0
        start = 0

        for index in range(len(gas)):
            current_gas += gas[index] - cost[index]

            if current_gas < 0:
                start = index + 1
                current_gas = 0

        return start