import heapq
from typing import List, Optional


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []
        heapq.heapify(min_heap)
        for i, list in enumerate(lists):
            if list:
                heapq.heappush(min_heap, (list.val, i, list))

        dummy = ListNode()
        cur = dummy
        while min_heap:
            _, i, node = heapq.heappop(min_heap)

            cur.next = node
            cur = cur.next

            if node.next:
                heapq.heappush(min_heap, (node.next.val, i, node.next))

        return dummy.next
