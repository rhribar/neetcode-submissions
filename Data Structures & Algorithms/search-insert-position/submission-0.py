class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        answer = len(nums)
        while l <= r:
            m = (l + r) // 2

            if nums[m] >= target:
                answer = m
                r = m - 1
            else:
                l = m + 1


        return answer

