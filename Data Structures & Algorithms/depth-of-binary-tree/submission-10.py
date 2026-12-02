# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # bfs
        if not root:
            return 0

        queue = deque([root])
        level = 0

        while queue:
            level_count = len(queue)

            for _ in range(level_count):
                current = queue.popleft()

                if current.left:
                    queue.append(current.left)
                
                if current.right:
                    queue.append(current.right)

            level += 1

        return level


            



        