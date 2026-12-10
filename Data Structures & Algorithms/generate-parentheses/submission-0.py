class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        open_count = 0
        close_count = 0

        def backtrack(subset, open_count, close_count):
            if open_count == n and close_count == n:
                res.append("".join(subset))
                return

            # We still have opening parentheses available.
            if open_count < n:
                subset.append("(")
                backtrack(subset, open_count + 1, close_count)
                subset.pop()

            # We may close only an opening parenthesis that already exists.
            if close_count < open_count:
                subset.append(")")
                backtrack(subset, open_count, close_count + 1)
                subset.pop()


        backtrack([], 0, 0)

        return res



        '''
        
        class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        nums.sort()

        def backtrack(index, subset, current_sum):
            if current_sum == target:
                res.append(subset.copy())
                return
            # i should check multiple of the same ones here

            for j in range(index, len(nums)):
                if current_sum + nums[j] > target:
                    break

                subset.append(nums[j])
                backtrack(j, subset, current_sum + nums[j])
                subset.pop()

        backtrack(0, [], 0)

        return res


        '''