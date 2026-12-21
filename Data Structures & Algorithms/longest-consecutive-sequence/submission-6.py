class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        my_set = set(nums)

        max_seq = 1

        for num in nums:
            if num - 1 not in my_set:
                current_seq = 1
                current = num

                while current + 1 in my_set:
                    current_seq += 1
                    current += 1

                max_seq = max(max_seq, current_seq)

        return max_seq