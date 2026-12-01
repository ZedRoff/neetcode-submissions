# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        cur1 = head
        cur2 = head
        for i in range(n):
            cur2 = cur2.next
        if cur2 is None:
            return cur1.next
        
        while cur2 is not None:
            if cur2.next is None:
                cur1.next = cur1.next.next
                break
            cur1 = cur1.next
            cur2 = cur2.next
        return dummy.next