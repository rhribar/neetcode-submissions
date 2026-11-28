class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nonzero_product = 1
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                nonzero_product *= num

        result = []

        for num in nums:
            if zero_count >= 2:
                result.append(0)
            elif zero_count == 1:
                if num == 0:
                    result.append(nonzero_product)
                else:
                    result.append(0)
            else:
                result.append(nonzero_product // num)

        return result