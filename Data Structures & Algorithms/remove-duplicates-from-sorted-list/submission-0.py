# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        values = set()
        previous = None
        current = head

        while current:
            if current.val in values:
                previous.next = current.next
            else:
                values.add(current.val)
                previous = current
                
            current = current.next

        return head

        