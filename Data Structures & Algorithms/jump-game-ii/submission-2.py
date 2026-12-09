class Solution:
    def jump(self, nums: List[int]) -> int:
        
        farthest = 0
        current_end = 0
        jumps = 0

        for index in range(len(nums) - 1):
            
            farthest = max(farthest, index + nums[index])

            if current_end == index:
                current_end = farthest
                jumps += 1

        return jumps
                
            