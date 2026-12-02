# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node):
            if not node:
                # height, longest diameter
                return [0, 0]

            left = dfs(node.left)
            right = dfs(node.right)

            connected_heights_of_root = left[0] + right[0]

            longest_diameter = max(left[1], right[1], connected_heights_of_root)

            return [1 + max(left[0], right[0]), longest_diameter]


        return dfs(root)[1]

            