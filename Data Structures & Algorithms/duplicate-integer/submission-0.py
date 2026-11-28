class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        filtered_set = set(nums)

        return len(filtered_set) != len(nums)