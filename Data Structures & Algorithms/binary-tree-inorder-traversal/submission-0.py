# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        results = []
        
        def dfs(cur):
            if cur is None:
                return
            if cur.left is not None:
                dfs(cur.left)
            results.append(cur.val)
            if cur.right is not None:
                dfs(cur.right)
            
        print(results)
        dfs(root)
        return results