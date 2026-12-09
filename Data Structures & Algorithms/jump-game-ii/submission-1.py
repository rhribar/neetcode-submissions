class Solution:
    def jump(self, nums: List[int]) -> int:
        
        farthest = 0
        current_end = 0
        jump = 0

        for index in range(len(nums) - 1):

            farthest = max(farthest, index + nums[index])

            if index == current_end:
                current_end = farthest
                jump += 1

        return jump
            