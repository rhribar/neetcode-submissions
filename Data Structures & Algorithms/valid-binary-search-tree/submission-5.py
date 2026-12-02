# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        results = []

        def dfs(node):
            if not node:
                return False

            dfs(node.left)
            results.append(node.val)
            dfs(node.right)


        dfs(root)
        
        res_index = len(results)

        for index in range(1, res_index):
            if results[index] <= results[index - 1]:
                return False

        return True
        