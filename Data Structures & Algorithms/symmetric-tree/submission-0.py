# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def is_mirror(left, right):
            if left is None and right is None:
                return True

            if left is None or right is None:
                return False

            if left.val != right.val:
                return False

            outer_mirrors = is_mirror(left.left, right.right)
            inner_mirrors = is_mirror(left.right, right.left)

            return outer_mirrors and inner_mirrors

        if root is None:
            return True

        return is_mirror(root.left, root.right)