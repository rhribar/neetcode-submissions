class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # get in the middle
        # compare in which direction

        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            middle_value = nums[middle]

            if middle_value == target:
                return middle
            
            if middle_value < target:
                left = middle + 1
            else:
                right = middle - 1

            
        return -1












        ''' if nums[0, nums.length // 2] > target:
            search(nums, target)
        else if nums[nums.length // 2, nums.length] < target:
            search(nums, target)
        else if nums '''

