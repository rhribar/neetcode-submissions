class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix_sum = [0]

        for num in nums:
            prefix_sum.append(prefix_sum[-1] + num)

        total_sum = prefix_sum[-1]

        for index, value in enumerate(nums):
            left_sum = prefix_sum[index]
            right_sum = total_sum - prefix_sum[index + 1]

            if left_sum == right_sum:
                return index

        return -1

