# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        d = ListNode(0,dummy)
        cur1 = l1
        cur2 = l2
        carry = 0
        while cur1 is not None and cur2 is not None:
            total = cur1.val + cur2.val + carry
            carry = total // 10
            dummy.val = total % 10
            cur1 = cur1.next
            cur2 = cur2.next
            if cur1 is None and cur2 is None and carry == 0:
                break
            else:
                dummy.next = ListNode(0,None)
                dummy = dummy.next
            
        while cur1 is not None:
            total = cur1.val+carry
            dummy.val = total % 10
            carry = total // 10
            cur1=cur1.next
            if cur1 is not None or carry != 0:
                dummy.next = ListNode(0, None)
                dummy = dummy.next
        while cur2 is not None:
            total = cur2.val+carry
            dummy.val = total % 10
            carry = total // 10
            cur2 = cur2.next
            if cur2 is not None or carry != 0:
                dummy.next = ListNode(0, None)
                dummy = dummy.next
        if cur1 is None and cur2 is None and not carry == 0:
            dummy.val = carry
        return d.next