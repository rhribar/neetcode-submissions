class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_product = [1]
        suffix_product = [1]

        for index, num in enumerate(nums):
            prefix_product.append(prefix_product[-1] * num)

        for index in range(len(nums) - 1, -1, -1):
            suffix_product.append(suffix_product[-1] * nums[index])

        res = [0] * len(nums)

        for index, num in enumerate(nums):
            right = len(nums) - 1 - index

            res[index] = prefix_product[index] * suffix_product[right]

        return res
