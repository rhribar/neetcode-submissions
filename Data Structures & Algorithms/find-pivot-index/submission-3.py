class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix_left = [0]

        for num in nums:
            prefix_left.append(prefix_left[-1] + num)

        prefix_right = [0]

        for num in reversed(nums):
            prefix_right.append(prefix_right[-1] + num)

        n = len(nums)

        for index in range(n):
            left_sum = prefix_left[index]
            right_sum = prefix_right[n - index - 1]

            if left_sum == right_sum:
                return index

        return -1
