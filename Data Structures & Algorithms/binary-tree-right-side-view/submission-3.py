from typing import List, Optional
from collections import deque


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        Run a BFS, and for each level, only add the last node in the level
        How to add the last node? -> level[-1]
        """
        if not root:
            return []
        q = deque([root])
        res = [root.val]

        while q:
            level_len = len(q)
            level = []
            for _ in range(level_len):
                node = q.popleft()

                for child in (node.left, node.right):
                    if child:
                        level.append(child.val)
                        q.append(child)
            if level:
                res.append(level[-1])

        return res
