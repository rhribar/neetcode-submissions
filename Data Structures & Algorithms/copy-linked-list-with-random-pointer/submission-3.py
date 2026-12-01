"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None

        # 1. Insert each copied node after its original.
        #
        # A -> B -> C
        # becomes:
        # A -> A' -> B -> B' -> C -> C'
        current = head

        while current:
            copied = Node(current.val)

            copied.next = current.next
            current.next = copied

            current = copied.next

        # 2. Connect random pointers in the copied nodes.
        current = head

        while current:
            copied = current.next

            if current.random:
                copied.random = current.random.next

            current = copied.next

        # 3. Separate the original and copied lists.
        original = head
        copied_head = head.next
        copied = copied_head

        while original:
            original.next = original.next.next

            if copied.next:
                copied.next = copied.next.next

            original = original.next
            copied = copied.next

        return copied_head