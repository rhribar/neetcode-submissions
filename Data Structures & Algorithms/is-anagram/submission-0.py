class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # i will use a set and a counter? i could use hashmap instead
        # wait i will use hashmap that stored boolean values

        count_char_dict = {}

        key = "".join(sorted(s))
        key2 = "".join(sorted(t))

        return key == key2
        

        
        