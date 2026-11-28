class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        # i will use a sliding window

        # whats the start case?

        # "bua"
        sliding_window = s[:k]

        vowels = set("aeiou")
        window_count = sum(character in vowels for character in sliding_window)
        max_vowels = window_count

        for right in range(k, len(s)):
            entering = s[right]
            leaving = s[right - k]

            if entering in vowels:
                window_count += 1

            if leaving in vowels:
                window_count -= 1

            max_vowels = max(max_vowels, window_count)

        return max_vowels
            



