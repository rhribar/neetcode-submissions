class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        substring_index = 0
        parent_index = 0

        while parent_index < len(t) and substring_index < len(s):
            if t[parent_index] == s[substring_index]:
                substring_index += 1

            parent_index += 1

        return substring_index == len(s)