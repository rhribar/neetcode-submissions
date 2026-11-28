class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        count = 0

        for start in range(len(nums)):
            current_sum = 0

            for end in range(start, len(nums)):
                current_sum += nums[end]

                # Current subarray:
                # nums[start:end + 1]

                # Add your divisibility check here.
                if current_sum % k == 0:
                    count += 1

        return count