class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        curr_end = 0
        farthest = 0

        for index in range(len(nums) - 1):
            farthest = max(farthest, index + nums[index])

            if curr_end == index:
                curr_end = farthest
                jumps += 1

        return jumps
            
