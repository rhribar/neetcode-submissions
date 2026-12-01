# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        dummy = ListNode(0)

        dummy.next = head

        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        times = right - left

        current = prev.next

        for _ in range(times):
            to_move = current.next

            current.next = to_move.next
            to_move.next = prev.next
            prev.next = to_move
        
        return dummy.next
            

            # prev current to move
            




            # to move
            # before
            # current
            # previous

        