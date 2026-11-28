class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")

        window_count = sum(character in vowels for character in s[:k])
        maximum = window_count

        for right in range(k, len(s)):
            window_count += s[right] in vowels
            window_count -= s[right - k] in vowels
            maximum = max(maximum, window_count)
            
        return maximum