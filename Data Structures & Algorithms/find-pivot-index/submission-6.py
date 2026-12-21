class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # maybe going one from the left and another from the right
        # prefix sum

        prefix_left = [0]
        prefix_right = [0]

        for index, num in enumerate(nums):
            prefix_left.append(prefix_left[-1] + num)

        for index in range(len(nums) - 1, -1, -1):
            prefix_right.append(prefix_right[-1] + nums[index])

        for index in range(len(nums)):
            left = index
            right = len(nums) - index - 1

            if prefix_left[left] == prefix_right[right]:
                return left

        return -1

