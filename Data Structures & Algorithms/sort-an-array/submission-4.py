class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.sortArrayHelper(nums, 0, len(nums) - 1)
        return nums

    def sortArrayHelper(self, nums, left, right):
        if left < right:
            pivot_index = self.pivot(nums, left, right)

            self.sortArrayHelper(nums, pivot_index + 1, right)
            self.sortArrayHelper(nums, left, pivot_index - 1)

    def pivot(self, nums, pivot_index, end_index):
        nums[pivot_index], nums[(pivot_index + end_index) // 2] = nums[(pivot_index + end_index) // 2], nums[pivot_index]
        swap_index = pivot_index

        for i in range(pivot_index + 1, end_index + 1):
            if nums[i] < nums[pivot_index]:
                swap_index += 1
                nums[i], nums[swap_index] = nums[swap_index], nums[i]

        nums[pivot_index], nums[swap_index] = nums[swap_index], nums[pivot_index]

        return swap_index