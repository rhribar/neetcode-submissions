# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []

        results = []

        def traverse(current):
            results.append(current.val)

            if current.left:
                traverse(current.left)
            if current.right:
                traverse(current.right)

        traverse(root)

        return results