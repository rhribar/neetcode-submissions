class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_products = [1] * len(nums)
        
        current_index = nums[0]
        
        running_mult = 0

        # for index, value in enumerate(nums[:current_index]):
        #    running_mult *= left_product[-1] * left_product[index]
        #    current_index += 1

        for index in range(1, len(nums)):
            left_products[index] = left_products[index - 1] * nums[index - 1]

        # print(left_products)
        
        right_products = [1] * len(nums)

        for index in range(len(nums) - 2, -1, -1):
            right_products[index] = right_products[index + 1] * nums[index + 1]

        # print(right_products)

        result = [1] * len(nums)

        for index in range(len(nums)):
            result[index] = left_products[index] * right_products[index]

        return result