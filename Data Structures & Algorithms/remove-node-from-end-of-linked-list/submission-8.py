# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            cur = cur.next
            length += 1

        cur1 = head
        to_remove = length - n
        if to_remove == 0:
            return head.next
            
        i = 0
        while cur1:
            if i == to_remove - 1:
                cur1.next = cur1.next.next
                break
            cur1 = cur1.next
            i += 1

        return head