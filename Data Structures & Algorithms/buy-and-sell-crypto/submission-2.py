class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0
        min_price = prices[0]

        for index in range(1, len(prices)):
            profit = prices[index] - min_price
            min_price = min(prices[index], min_price)
            max_profit = max(max_profit, profit)

        return max_profit