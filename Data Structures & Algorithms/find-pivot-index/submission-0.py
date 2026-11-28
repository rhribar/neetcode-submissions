class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix_sum = [0]

        for num in nums:
            prefix_sum.append(prefix_sum[-1] + num)

        total_sum = prefix_sum[-1]

        for index, value in enumerate(nums):
            left_sum = prefix_sum[index]
            right_sum = total_sum - prefix_sum[index + 1]

            if right_sum == left_sum:
                return index

        return -1


"""To find index where leftSum == rightSum -> Get sum of all elements (total).
right sum = total - leftSum - element at current index
If this equals to left sum i.e; prefixSum[i] return the ith index.
"""