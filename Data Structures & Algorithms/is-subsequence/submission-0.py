class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        substring_index = 0
        
        parent_index = 0

        count = 0

        while parent_index <= len(t) - 1 and substring_index <= len(s) - 1:
            if s[substring_index] == t[parent_index]:
                count += 1
                substring_index += 1
            
            parent_index += 1


        return count == len(s)

                # i just need to keep track