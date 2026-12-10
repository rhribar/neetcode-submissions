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
                    return

                subset.append(nums[j])
                backtrack(j, subset, current_sum + nums[j])
                subset.pop()

        backtrack(0, [], 0)

        return res
