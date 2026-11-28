class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest_sequence = 0

        for index, num in enumerate(nums):
            if num - 1 not in nums_set:
                current_sequence = 1
                current_element = num

                while current_element + 1 in nums_set:
                    current_sequence += 1
                    current_element += 1

                longest_sequence = max(current_sequence, longest_sequence)    

        return longest_sequence