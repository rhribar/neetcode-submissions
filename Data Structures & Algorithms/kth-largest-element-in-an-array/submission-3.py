class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        sorted_arr = sorted(nums)

        # print(nums, sorted_arr, sorted_arr[len(sorted_arr) - k], len(sorted_arr) - k)
        return sorted_arr[len(sorted_arr) - k]