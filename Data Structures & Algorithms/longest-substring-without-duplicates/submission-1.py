class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_sub = 0
        left = 0

        for right in range(len(s)):
            while s[right] in s[left:right]:
                left += 1
                
            longest_sub = max(longest_sub, right - left + 1)

        return longest_sub
        