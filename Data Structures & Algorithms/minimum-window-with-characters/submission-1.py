from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = defaultdict(int)

        have = 0
        required = len(need)
        left = 0
        best = ""

        for right, char in enumerate(s):
            if char in need:
                window[char] += 1

                if window[char] == need[char]:
                    have += 1

            while have == required:
                if not best or right - left + 1 < len(best):
                    best = s[left:right + 1]

                left_char = s[left]

                if left_char in need:
                    if window[left_char] == need[left_char]:
                        have -= 1

                    window[left_char] -= 1

                left += 1

        return best