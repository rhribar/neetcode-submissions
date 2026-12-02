# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        current_sum = 0

        # top down

        def dfs(node, current_sum):
            if not node:
                return False

            current_sum += node.val

            if not node.left and not node.right: # we go down to the leaf
                return current_sum == targetSum

            return dfs(node.left, current_sum) or dfs(node.right, current_sum)

        return dfs(root, current_sum)



