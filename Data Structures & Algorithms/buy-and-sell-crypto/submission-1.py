class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for index in range(1, len(prices)):
            min_price = min(min_price, prices[index])
            max_profit = max(max_profit, prices[index] - min_price)

        return max_profit
