# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        dummy.next = head

        # start
        slow, fast = dummy, dummy
        for _ in range(n):
            fast = fast.next
        
        # go to end of list
        while fast.next:
            slow = slow.next
            fast = fast.next
        
        # remove node
        remove = slow.next
        slow.next = remove.next
        return dummy.next