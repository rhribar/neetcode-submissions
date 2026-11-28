class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0

        for right in range(len(s)):
            while s[right] in s[left:right]:
                left += 1

            current_length = right - left + 1
            longest = max(longest, current_length)

        return longest