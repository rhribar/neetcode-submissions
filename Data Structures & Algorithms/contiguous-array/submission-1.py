class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_index = {0: -1}
        balance = 0
        longest = 0

        for index, num in enumerate(nums):
            balance += 1 if num == 1 else -1

            if balance in first_index:
                length = index - first_index[balance]
                longest = max(longest, length)
            else:
                first_index[balance] = index
        
        return longest
            
            


