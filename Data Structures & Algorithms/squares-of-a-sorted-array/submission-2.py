class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        
        start = 0
        end = len(nums) - 1

        write = len(nums) - 1

        res = [0] * len(nums)

        while start <= end:
            if abs(nums[start]) > abs(nums[end]):
                res[write] = nums[start] * nums[start]
                start += 1
            else:
                res[write] = nums[end] * nums[end]
                end -= 1

            write -= 1

        return res
