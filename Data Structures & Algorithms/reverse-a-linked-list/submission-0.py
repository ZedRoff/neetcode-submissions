# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = head
        if head is None:
            return head
        cur2 = head.next
        cur1.next = None
        while cur2 is not None:
            a = cur2.next
            cur2.next = cur1
            cur1 = cur2
            cur2 = a
        return cur1