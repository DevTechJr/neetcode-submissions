import heapq

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        minHeap = []

        # Add the head of every non-empty list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(minHeap, (node.val, i, node))

        dummy = ListNode(0)
        cur = dummy

        while minHeap:

            # Get smallest available node
            val, i, node = heapq.heappop(minHeap)

            # Attach to result
            cur.next = node
            cur = cur.next

            # Add next node from the same original list
            if node.next:
                heapq.heappush(minHeap, (node.next.val, i, node.next))

        return dummy.next