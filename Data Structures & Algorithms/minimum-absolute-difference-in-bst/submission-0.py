# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        res = float('inf')
        prev = float('-inf')

        def dfs(node):
            nonlocal res, prev
            if not node:
                return

            dfs(node.left)
            res = min(res, node.val - prev)
            prev = node.val
            dfs(node.right)

        dfs(root)
        return res