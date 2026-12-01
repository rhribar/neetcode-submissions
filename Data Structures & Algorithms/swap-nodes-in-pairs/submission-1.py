# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        dummy = ListNode(0)

        dummy.next = head
        
        prev = dummy
        first = prev.next

        while first and first.next:
            second = first.next
            
            first.next = second.next
            second.next = first
            prev.next = second

            prev = first
            first = first.next
        
        return dummy.next

