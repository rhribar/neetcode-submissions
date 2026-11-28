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
            next_node = current_node.next

            previous_value = previous_node.val if previous_node is not None else None
            next_value = next_node.val if next_node is not None else None

            print(
                "previous:", previous_value,
                "current:", current_node.val,
                "next:", next_value,
            )

            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node

        return previous_node





        