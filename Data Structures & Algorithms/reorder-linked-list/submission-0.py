# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow

        # split list
        second_list = middle.next
        middle.next = None

        # reverse list
        prev = None
        curr = second_list
        
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # merge the two lists
        first = head
        second = prev

        while second:
            temp_first, temp_second = first.next, second.next
            first.next = second
            second.next = temp_first
            first = temp_first
            second = temp_second


        