class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        frequencies = [0] * 26

        for char in s:
            index = ord(char) - ord("a")
            frequencies[index] += 1

        for char in s: # enumerate
            index = ord(char) - ord("a")

            if frequencies[index] == 1:
                return s.index(char)
               

        return -1
