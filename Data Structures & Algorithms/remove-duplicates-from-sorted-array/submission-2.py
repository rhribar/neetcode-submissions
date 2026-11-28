class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # lookahead

        write_pointer = 1

        for read_pointer in range(1, len(nums)):
            if nums[write_pointer - 1] != nums[read_pointer]:
                nums[write_pointer] = nums[read_pointer]
                write_pointer += 1

        print(write_pointer, nums, nums[write_pointer:])
        return len(nums[:write_pointer])