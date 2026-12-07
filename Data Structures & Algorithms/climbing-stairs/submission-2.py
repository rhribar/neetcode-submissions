class Solution:
    def climbStairs(self, n: int) -> int:
        ways = [0, 1, 2]

        for step in range(3, n + 1):
            res = ways[step - 2] + ways[step - 1]
            ways.append(res)

        return ways[n]