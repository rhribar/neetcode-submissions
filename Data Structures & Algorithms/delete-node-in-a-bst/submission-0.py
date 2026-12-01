# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return root

        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if root.left is None and root.right is None:
                return None
            elif root.left is None:
                root = root.right
            elif root.right is None:
                root = root.left
            else:
                min_val = self.minVal(root.right)
                root.val = min_val
                root.right = self.deleteNode(root.right, min_val)

        return root


    def minVal(self, node) -> int:
        while node.left:
            node = node.left

        return node.val