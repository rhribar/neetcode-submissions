# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        runningSum = 0

        def dfs(current, currentSum):
            if not current:
                return False

            currentSum += current.val

            if not current.left and not current.right:
                return currentSum == targetSum

            return dfs(current.left, currentSum) or dfs(current.right, currentSum)

        return dfs(root, runningSum)