# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        results = []
        def dfs(cur):
            if cur is None:
                return
            results.append(cur.val)
            if cur.left is not None:
                dfs(cur.left)
            if cur.right is not None:
                dfs(cur.right)
        dfs(root)
        return results