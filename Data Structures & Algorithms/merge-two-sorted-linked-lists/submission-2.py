# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        cur1 = list1
        cur2 = list2
        cur3 = ListNode(0)
        h = cur3
        while cur1 is not None and cur2 is not None:
            if cur1.val < cur2.val:
                cur3.val = cur1.val
                cur1 = cur1.next
            else:
                cur3.val = cur2.val
                cur2 = cur2.next
            cur3.next = ListNode(0)
            cur3 = cur3.next
        if cur1 is not None:
            cur3.val = cur1.val
            cur3.next = cur1.next
        if cur2 is not None:
            cur3.val = cur2.val
            cur3.next = cur2.next
        return h