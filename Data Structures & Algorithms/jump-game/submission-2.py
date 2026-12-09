class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for index, jump_val in enumerate(nums):
            if index > farthest:
                return False

            farthest = max(farthest, index + jump_val)

        return True