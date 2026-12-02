# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return [] # is this ok

        # 1 indexes!

        results = []

        def traverse(current):
            if current.left:
                traverse(current.left)

            results.append(current.val)

            if current.right:
                traverse(current.right)

        traverse(root)

        # k is 1 indexed
        return results[k - 1]


            