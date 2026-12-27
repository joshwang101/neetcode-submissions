from typing import List
from collections import defaultdict, deque


class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        # build adjancency list from tree
        adj = defaultdict(list)

        def dfs(node):
            for child in (node.left, node.right):
                if child:
                    adj[node].append(child)
                    adj[child].append(node)
                    dfs(child)

        dfs(root)

        # run a BFS from target node, and record all neighbors at the kth level
        q = deque([target])
        visited = {target}
        res = []
        level = 0

        while q:
            level_len = len(q)
            for _ in range(level_len):
                node = q.popleft()
                if level == k:
                    res.append(node.val)

                for neighbor in adj[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        q.append(neighbor)
            level += 1

        return res
