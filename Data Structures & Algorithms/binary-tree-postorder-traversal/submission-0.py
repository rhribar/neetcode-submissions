# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []

        results = []

        def traverse(current):

            if current.left:
                traverse(current.left)

            if current.right:
                traverse(current.right)

            results.append(current.val)

        traverse(root)

        return results
