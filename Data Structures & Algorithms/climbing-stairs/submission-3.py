class Solution:
    def climbStairs(self, n: int) -> int:
        ways = [0] * (n + 1)

        if n <= 2:
            return n

        ways[0] = 0
        ways[1] = 1
        ways[2] = 2

        for step in range(3, n + 1):
            ways[step] = ways[step - 2] + ways[step - 1]

        return ways[n]