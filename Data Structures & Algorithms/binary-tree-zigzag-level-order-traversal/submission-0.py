from typing import List, Optional
from collections import deque


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q = deque([root])
        res = []
        level = 0

        while q:
            path = []
            for _ in range(len(q)):
                node = q.popleft()
                path.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if level % 2 == 0:
                res.append(path)
            else:
                res.append(path[::-1])
            level += 1

        return res
