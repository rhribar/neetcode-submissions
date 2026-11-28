class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_indices = {0: [-1]}
        current_sum = 0
        results = []

        for index, num in enumerate(nums):
            current_sum += num
            needed = current_sum - k

            for earlier_index in prefix_indices.get(needed, []):
                results.append([earlier_index + 1, index])

            prefix_indices.setdefault(current_sum, []).append(index)

        return len(results)