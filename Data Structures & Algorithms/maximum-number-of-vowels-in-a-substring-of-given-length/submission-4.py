class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        left = 0
        max_vowels = 0
        max_vowels1 = 0

        for right in range(len(s)):
            if s[right] == "o" or s[right] == "e" or s[right] == "i" or s[right] == "u" or s[right] == "a":
                max_vowels += 1

            if right - left + 1 > k:
                if s[left] == "o" or s[left] == "e" or s[left] == "i" or s[left] == "u" or s[left] == "a":
                    max_vowels -= 1
                left += 1

            if right - left + 1 == k:
                max_vowels1 = max(max_vowels, max_vowels1)
        
        return max_vowels1
