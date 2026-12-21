class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t = dict()
        t_to_s = dict()

        for i in range(len(s)):
            char_s, char_t = s[i], t[i]

            if char_s in s_to_t and s_to_t[char_s] != char_t:
                return False

            if char_t in t_to_s and t_to_s[char_t] != char_s:
                return False

            s_to_t[char_s] = char_t
            t_to_s[char_t] = char_s

        return True