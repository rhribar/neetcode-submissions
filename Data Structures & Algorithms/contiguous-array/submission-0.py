class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        balance = 0
        first_index = {0: -1}
        longest = 0

        for index, num in enumerate(nums):
            balance += 1 if num == 1 else -1

            if balance in first_index:
                length = index - first_index[balance]
                longest = max(longest, length)
            else:
                first_index[balance] = index

        return longest

    """For every number:
Update balance with +1 or -1.
If the balance has appeared:calculate the distance from its earliest index;
update longest.

Otherwise:save the current index as its first occurrence.

Store only the first occurrence because the earliest matching index creates the longest possible subarray.
Try completing it from that outline."""
