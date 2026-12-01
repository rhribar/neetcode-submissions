# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        carry = 0

        current1 = l1
        current2 = l2

        while current1 or current2 or carry:
            value1 = current1.val if current1 else 0
            value2 = current2.val if current2 else 0

            current_sum = value1 + value2

            if carry == 1:
                current_sum += 1

            if current_sum >= 10:
                carry = 1
                value = current_sum - 10
            else:
                value = current_sum
                carry = 0

            current.next = ListNode(value)

            if current1:
                current1 = current1.next

            if current2:
                current2 = current2.next
            current = current.next

        return dummy.next
