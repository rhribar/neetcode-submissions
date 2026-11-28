class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = {0: 1}
        current_sum = 0
        result = 0

        for num in nums:
            current_sum += num
            needed_prefix = current_sum - k

            if needed_prefix in prefix_count:
                result += prefix_count[needed_prefix]

            prefix_count[current_sum] = (
                prefix_count.get(current_sum, 0) + 1
            )

        return result