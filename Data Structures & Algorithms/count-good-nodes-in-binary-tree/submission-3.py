# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0

        def dfs(node, upper_bound):
            nonlocal good
            if not node:
                return 0
            
            if node.val >= upper_bound:
                good += 1

            upper_bound = max(upper_bound, node.val)
            left = dfs(node.left, upper_bound)
            right = dfs(node.right, upper_bound)

        dfs(root, root.val)
        return good