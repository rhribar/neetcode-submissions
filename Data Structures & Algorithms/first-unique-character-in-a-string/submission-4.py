class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = {}

        for char in s:
            counts[char] = counts.get(char, 0) + 1

        for index, char in enumerate(s):
            if counts[char] == 1:
                return index

        return -1