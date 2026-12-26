# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        results = []
        def dfs(cur):
            if cur is None:
                return
            
            dfs(cur.left)
            dfs(cur.right)
            results.append(cur.val)
        dfs(root)
        return results