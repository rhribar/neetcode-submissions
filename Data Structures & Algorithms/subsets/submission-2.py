class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        current_subset = []

        def dfs(index):
            if index == len(nums):
                res.append(current_subset.copy())
                return

            current_subset.append(nums[index])

            dfs(index + 1)

            current_subset.pop()

            dfs(index + 1)



        dfs(0)

        return res



#         """
#         def letter_combination(n: int) -> list[str]:
#     res: list[str] = []

#     def dfs(start_index: int, path: list[str]) -> None:
#         if start_index == n:
#             res.append("".join(path))
#             return
#         for letter in "ab":
#             path.append(letter)
#             dfs(start_index + 1, path)
#             path.pop()

#     dfs(0, [])
#     return res

# if __name__ == "__main__":
#     n = int(input())
#     res = letter_combination(n)
#     for line in sorted(res):
#         print(line)

# """