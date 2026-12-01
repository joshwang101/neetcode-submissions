# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # now, slow is in the middle and fast is at the end
        second_half = slow.next
        slow.next = None
        
        # reverse second half
        prev = None
        cur = second_half

        while cur:
            next_ = cur.next
            cur.next = prev
            prev = cur
            cur = next_
        
        # merge the two lists, starting with first
        first = head
        second = prev

        while second:
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next

            first = first_next
            second = second_next



        
            