class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        needed_dict = {}

        for index, num in enumerate(nums):
            needed = target - num

            if needed in needed_dict:
                return [needed_dict[needed], index]

            needed_dict[num] = index

        return []