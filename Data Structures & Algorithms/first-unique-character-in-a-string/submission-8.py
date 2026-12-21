class Solution:
    def firstUniqChar(self, s: str) -> int:
        frequencies = [0] * 26

        for char in s:
            i = ord(char) - ord("a")
            frequencies[i] += 1

        for index, char in enumerate(s): # enumerate
            i = ord(char) - ord("a")

            if frequencies[i] == 1:
                return index

        return -1
