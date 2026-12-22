class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        left = 0
        window_count = 0
        max_vowels = 0

        vowels = set("aeiou")

        for right in range(len(s)):
            if s[right] in vowels:
                window_count += 1

            if right - left + 1 > k:
                if s[left] in vowels:
                    window_count -= 1
                
                left += 1

            if right - left + 1 == k:
                max_vowels = max(window_count, max_vowels)

            
        return max_vowels

        

