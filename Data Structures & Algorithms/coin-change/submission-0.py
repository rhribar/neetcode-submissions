class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # inf cuz we minimize n of coins
        # we loop through all of coins, we can choose one coin many times
        # we minimize the number of coins each step, we need number of coins    

        min_coins = [float('inf')] * (amount + 1)
        min_coins[0] = 0

        for amnt in range(1, amount + 1):
            for coin in coins:
                if amnt >= coin:
                    best_so_far = min_coins[amnt]
                    count_if_this_is_last = min_coins[amnt - coin] + 1
                    min_coins[amnt] = min(best_so_far, count_if_this_is_last)
        
        if min_coins[-1] == float('inf'):
            return -1

        return min_coins[-1]



