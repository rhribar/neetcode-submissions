class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_frequency = defaultdict(int)
        prefix_frequency[0] = 1

        prefix_sum = 0
        subarray_count = 0

        for num in nums:
            prefix_sum += num

            subarray_count += prefix_frequency[prefix_sum - k]
            prefix_frequency[prefix_sum] += 1

        return subarray_count