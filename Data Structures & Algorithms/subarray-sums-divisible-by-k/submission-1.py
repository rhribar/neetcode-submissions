class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        remainder_counts = defaultdict(int)
        remainder_counts[0] = 1

        prefix_sum = 0
        result = 0

        for num in nums:
            prefix_sum += num
            remainder = prefix_sum % k

            result += remainder_counts[remainder]
            remainder_counts[remainder] += 1

        return result