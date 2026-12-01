"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        # keep a hash table to track the random variable
        old_to_new = {}

        # iterate once to clone the linked list
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next
        
        # iterate again to create the linked list with next and random pointers
        new_head = old_to_new[head]
        new = new_head

        while head:
            new.next = old_to_new.get(head.next)
            new.random = old_to_new.get(head.random)
            new = new.next
            head = head.next
        
        return new_head


