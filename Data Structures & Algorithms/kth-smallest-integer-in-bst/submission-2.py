# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        results = []

        def inorder_dfs(node):
            if not node:
                return None

            inorder_dfs(node.left)
            results.append(node.val)
            inorder_dfs(node.right)

        inorder_dfs(root)

        return results[k - 1]


            