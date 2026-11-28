class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        
        vowels = set("aeiou")

        sliding_window = s[:k]

        max_vowels = sum(char in vowels for char in sliding_window)

        sliding_window_count = max_vowels

        for right in range(k, len(s)):
            if s[right] in vowels:
                sliding_window_count += 1

            if s[right - k] in vowels:
                sliding_window_count -= 1

            max_vowels = max(sliding_window_count, max_vowels)

        return max_vowels
