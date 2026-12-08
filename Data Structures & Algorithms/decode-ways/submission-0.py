class Solution:
    def numDecodings(self, s: str) -> int:
        ways = [0] * (len(s) + 1)
        ways[0] = 1

        for end in range(1, len(s) + 1):
            if s[end - 1] != "0":
                ways[end] += ways[end - 1]
            
            if end >= 2:
                two_digits = int(s[end - 2:end])

                if 10 <= two_digits <= 26:
                    ways[end] += ways[end - 2]

        return ways[-1]

