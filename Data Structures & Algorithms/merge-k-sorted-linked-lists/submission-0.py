# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # use heap to store first elemnt

        heap = []

        for list_index, node in enumerate(lists):
            if node is not None:
                heapq.heappush(
                    heap,
                    (node.val, list_index, node)
                )

        dummy = ListNode(0)
        tail = dummy

        while len(heap) > 0:
            value, list_index, node = heapq.heappop(heap)

            tail.next = node
            tail = node

            if node.next is not None:
                heapq.heappush(
                    heap,
                    (node.next.val, list_index, node.next)
                )

        return dummy.next