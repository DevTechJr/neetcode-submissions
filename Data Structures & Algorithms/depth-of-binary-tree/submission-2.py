# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        count = 0
        def dfs(cur, temp):
            nonlocal count
            if cur is None:
                count = max(count, temp)
                return
            temp += 1
            dfs(cur.left, temp)
            dfs(cur.right, temp)
            
        dfs(root, 0)
        return count
