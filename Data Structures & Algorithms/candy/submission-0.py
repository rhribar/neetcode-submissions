class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        # Satisfy every increasing slope from left to right.
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        # Satisfy every increasing slope from right to left.
        # Keep the larger requirement from either direction.
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(
                    candies[i],
                    candies[i + 1] + 1,
                )

        return sum(candies)