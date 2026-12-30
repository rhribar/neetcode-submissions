class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best_ending_here = nums[0]
        best_anywhere = nums[0]

        for index in range(1, len(nums)):
            extend_previous = best_ending_here + nums[index]
            start_new = nums[index]

            best_ending_here = max(extend_previous, start_new)
            best_anywhere = max(best_anywhere, best_ending_here)

        return best_anywhere