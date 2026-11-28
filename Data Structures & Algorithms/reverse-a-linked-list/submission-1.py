# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        current_node = head
        previous_node = None

        while current_node is not None:

            next_node = current_node.next # set next node
            current_node.next = previous_node # set next node of the current to previous node, reverse
            previous_node = current_node # remember previous node
            current_node = next_node # set next node

        return previous_node
