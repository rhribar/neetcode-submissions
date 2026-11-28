class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # with hashmap
        count_dict = {}

        for char in s:
            count_dict[char] = count_dict.get(char, 0) + 1

        for char in t:
            count_dict[char] = count_dict.get(char, 0) - 1

        for count in count_dict.values():
            if count != 0:
                return False

            
        return True