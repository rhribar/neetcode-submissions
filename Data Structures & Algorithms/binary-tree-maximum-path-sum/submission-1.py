# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node):
            if not node:
                # (best one-sided gain, best complete path anywhere in subtree)
                return [0, float("-inf")]

            left = dfs(node.left)

            right = dfs(node.right)

            left_gain = max(left[0], 0)
            right_gain = max(right[0], 0)

            gain_to_parent = (
                node.val + max(left_gain, right_gain)
            )
            
            path_through_current = (
                node.val + left_gain + right_gain
            )

            best_complete_path = max(
                left[1],
                right[1],
                path_through_current,
            )

            return [gain_to_parent, best_complete_path]

        # i need to remember max number!
        return dfs(root)[1]


        