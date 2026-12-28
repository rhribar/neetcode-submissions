class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        left = 0

        for right in range(len(s)):
            while s[right] in s[left:right]:
                left += 1

            longest = max(longest, right - left + 1)

        return longest