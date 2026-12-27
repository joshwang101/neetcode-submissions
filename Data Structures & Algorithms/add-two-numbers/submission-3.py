from typing import Optional


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = cur = ListNode()
        carry = 0

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            total = v1 + v2 + carry
            carry = 0
            if total >= 10:
                total -= 10
                carry = 1

            cur.next = ListNode(val=total)
            cur = cur.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return head.next
