class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(left: int, right: int) -> int:
            # Base case: no candidates remain.
            if left > right:
                return -1

            middle = (left + right) // 2
            middle_value = nums[middle]

            if middle_value == target:
                return middle

            if middle_value < target:
                return binary_search(middle + 1, right)

            return binary_search(left, middle - 1)

        return binary_search(0, len(nums) - 1)