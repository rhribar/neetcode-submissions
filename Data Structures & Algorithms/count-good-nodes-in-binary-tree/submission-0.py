# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, max_so_far):
            if not node:
                # is good, max so far, 
                return 0

            current_count = 0

            if node.val >= max_so_far:
                current_count = 1

            new_maximum = max(node.val, max_so_far)

            left_count = dfs(node.left, new_maximum)
            right_count = dfs(node.right, new_maximum)

            return current_count + left_count + right_count
    
        return dfs(root, root.val)