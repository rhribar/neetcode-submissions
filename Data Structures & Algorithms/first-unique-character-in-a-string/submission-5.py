class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq_map = dict()

        for char in s:
            freq_map[char] = freq_map.get(char, 0) + 1

        for char in freq_map:
            if freq_map[char] == 1:
                return s.index(char)

        return -1
