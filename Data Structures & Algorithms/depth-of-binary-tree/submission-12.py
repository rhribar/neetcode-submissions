# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # b g r

        if not root:
            return 0


        def dfs(node):
            if not node:
                return 0

            sum_left = dfs(node.left)
            sum_right = dfs(node.right)

            return 1 + max(sum_left, sum_right)

        return dfs(root)

