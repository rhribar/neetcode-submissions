class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write_pointer = 0
        previous_value = None

        for value in nums:
            if value != previous_value:
                nums[write_pointer] = value
                write_pointer += 1
                previous_value = value

        return write_pointer