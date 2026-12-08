class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # compare i and j, we can do this in n2,
        # each starts at 1
        # dp of max subsequence

        dp = [1] * (len(nums))

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    dp[j] = max(dp[j], dp[i] + 1)

        return max(dp)