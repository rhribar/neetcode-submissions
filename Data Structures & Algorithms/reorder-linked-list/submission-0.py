class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # Find the end of the first half.
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Split the lists.
        second = slow.next
        slow.next = None

        # Reverse the second half.
        previous = None

        while second:
            next_node = second.next
            second.next = previous
            previous = second
            second = next_node

        # Weave the two halves.
        first = head
        second = previous

        while second:
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next

            first = first_next
            second = second_next