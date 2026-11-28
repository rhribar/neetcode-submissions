class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        substring_index = 0
        parent_index = 0

        while parent_index < len(t) and substring_index < len(s) :
            if s[substring_index] == t[parent_index]:
                substring_index += 1
            
            parent_index += 1


        return substring_index == len(s)

                # i just need to keep track