# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        results = []

        def traverse(current):
            if current.left:
                traverse(current.left)
            
            results.append(current.val)

            if current.right:
                traverse(current.right)

        traverse(root)

        print(results)

        for index in range(1, len(results)):
            if results[index] <= results[index - 1]:
                return False
        
        return True
            