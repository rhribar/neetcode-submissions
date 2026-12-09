class Solution:
    def canCompleteCircuit(
        self,
        gas: List[int],
        cost: List[int],
    ) -> int:
        # If the total available gas is smaller than the total cost,
        # completing the full circuit is impossible from any station.
        if sum(gas) < sum(cost):
            return -1

        # Gas currently available for our candidate journey.
        current_gas = 0

        # Current candidate for the starting station.
        start = 0

        for index in range(len(gas)):
            # Collect gas at this station and pay the cost of
            # travelling from this station to the next one.
            current_gas += gas[index] - cost[index]

            # The current candidate cannot reach the next station.
            if current_gas < 0:
                # None of the stations between the previous candidate
                # and this index can be a valid starting point.
                #
                # Therefore, the next possible candidate is index + 1.
                start = index + 1

                # Test the new candidate with an empty tank.
                current_gas = 0

        # The initial total-gas check guarantees this candidate works.
        return start