class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        greed_pointer = 0
        cookie_pointer = 0

        res = 0

        while greed_pointer < len(g) and cookie_pointer < len(s):
            if g[greed_pointer] <= s[cookie_pointer]:
                res += 1
                greed_pointer += 1
                cookie_pointer += 1
            else:
                cookie_pointer += 1

        return res

# Time:  O(g log g + s log s)
# Space: O(1) auxiliary, ignoring sorting implementation