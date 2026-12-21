class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        prefix_product = 1

        for index in range(len(nums)):
            res[index] = prefix_product
            prefix_product *= nums[index]

        suffix_product = 1

        for index in range(len(nums) - 1, -1, -1):
            res[index] *= suffix_product
            suffix_product *= nums[index]

        return res

        ''' class Solution:
        def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        prefix_product = 1

        for index in range(len(nums)):
            res[index] = prefix_product
            prefix_product *= nums[index]

        suffix_product = 1

        for index in range(len(nums) - 1, -1, -1):
            res[index] *= suffix_product
            suffix_product *= nums[index]

        return res '''
        
        
        
        ''' class Solution:
        def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        prefix = 1

        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1

        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res '''
        
        
        
        
        """prefix_product = [1]
        suffix_product = [1]

        for index, num in enumerate(nums):
            prefix_product.append(prefix_product[-1] * num)

        for index in range(len(nums) - 1, -1, -1):
            suffix_product.append(suffix_product[-1] * nums[index])

        res = [0] * len(nums)

        for index, num in enumerate(nums):
            right = len(nums) - 1 - index

            res[index] = prefix_product[index] * suffix_product[right]

        return res"""
