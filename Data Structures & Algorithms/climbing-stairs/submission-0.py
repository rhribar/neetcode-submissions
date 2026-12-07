class Solution:
    def climbStairs(self, n: int) -> int:
        # this is fib just shifted by one
        stair_list = [0, 1, 2]

        for i in range(3, n + 1):
            stair_list_res = stair_list[i - 2] + stair_list[i - 1]
            stair_list.append(stair_list_res)

        return stair_list[n]