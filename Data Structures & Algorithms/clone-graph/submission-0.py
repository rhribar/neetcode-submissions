"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        

        """
        Use a dictionary:
copies = {}
For dfs(node):
If node was already copied, return copies[node].
Create and store its clone immediately.
DFS through every neighbor.
Append each cloned neighbor to the clone’s neighbor list.
Return the clone.
Storing the clone before exploring neighbors is crucial because graphs can cycle:
        
        """

        copies = {}

        def dfs(node):
            if node in copies:
                return copies[node]

            copy = Node(node.val)

            copies[node] = copy

            for neighbor in node.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy

        return dfs(node) if node else None