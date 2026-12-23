# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        prev = dummy

        for i in range(left-1):
            prev = prev.next
        
        # prev is one before left
        cur = prev.next

        before = None
        for i in range(right-left + 1):
            after = cur.next
            cur.next = before
            before = cur
            cur = after
        prev.next.next = cur
        prev.next = before
        return dummy.next