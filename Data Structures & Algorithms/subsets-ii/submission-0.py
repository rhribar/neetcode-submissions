class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        result = []
        subset = []

        def backtrack(start_index):
            # Every current path is a valid subset.
            result.append(subset.copy())

            for index in range(start_index, len(nums)):
                # Skip duplicate choices at the same recursion level.
                if (
                    index > start_index
                    and nums[index] == nums[index - 1]
                ):
                    continue

                # Choose the current number.
                subset.append(nums[index])

                # Elements cannot be reused, so begin after this index.
                backtrack(index + 1)

                # Undo the choice.
                subset.pop()

        backtrack(0)
        return result