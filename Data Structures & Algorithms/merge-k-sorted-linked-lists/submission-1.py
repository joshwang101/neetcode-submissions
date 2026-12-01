# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # create result linked list
        # while the heap exists:
        # add the smallest item of the heap to the result linked list
        # move to the next node of the list for the item added, and add it to the heap
        dummy = res = ListNode()
        heap = []
        heapq.heapify(heap)

        # add all of the first items to a min heap
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))

        while heap:
            # print(res)
            _, i, smallest = heapq.heappop(heap)
            dummy.next = smallest # pops the pointer to the smallest element
            dummy = dummy.next

            if smallest.next is not None:
                heapq.heappush(heap, (smallest.next.val, i, smallest.next))

        return res.next