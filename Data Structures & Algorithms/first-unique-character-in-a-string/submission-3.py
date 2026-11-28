class Solution:
    def firstUniqChar(self, s: str) -> int:
        # frequency map?

        # using python's preservation of insertion order 

        count_dict = {}

        for char in s:
            count_dict[char] = count_dict.get(char, 0) + 1

        for index, char in enumerate(s):
            if count_dict[char] == 1:
                return index

        return -1