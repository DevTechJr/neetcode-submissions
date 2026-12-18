class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)
        groupPrev = dummy

        while True:

            # Find the kth node
            kth = groupPrev

            for i in range(k):
                kth = kth.next

                if not kth:
                    return dummy.next

            # Save node after the group
            groupNext = kth.next

            # Reverse the group
            prev = groupNext
            cur = groupPrev.next

            while cur != groupNext:
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp

            # Reconnect the reversed group
            groupStart = groupPrev.next
            groupPrev.next = kth

            # Move to the next group
            groupPrev = groupStart

        return dummy.next