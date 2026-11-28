class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        
        vowels = set("aeiou")

        sliding_window = s[:k]

        vowel_count = sum(char in vowels for char in sliding_window)

        max_count = vowel_count

        for right in range(k, len(s)):

            entering = s[right]
            leaving = s[right - k]
            
            if entering in vowels:
                vowel_count += 1

            if leaving in vowels:
                vowel_count -= 1

            max_count = max(vowel_count, max_count)
            
        return max_count
                
        

