# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        # when fast reaches the end slow will be at the middle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow is the first_list, splitting the lists
        second_list = slow.next
        slow.next = None

        # reversing second
        prev = None
        while second_list:
            temp = second_list.next
            second_list.next = prev
            prev = second_list
            second_list = temp
        
        # merging the first list and reversed second list
        first, second = head, prev
        while first and second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
        
            first, second, = temp1, temp2

        