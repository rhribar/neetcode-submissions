# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        def dfs(current):
            left_depth = 0
            if current.left:
                left_depth = dfs(current.left)

            right_depth = 0
            if current.right:
                right_depth = dfs(current.right)

            return 1 + max(left_depth, right_depth)

        return dfs(root)