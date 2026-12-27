# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(cur):
            if cur is None:
                return (0,0)
            
            left = dfs(cur.left)
            right = dfs(cur.right)

            # rob here, skip children
            rob = cur.val + left[1] + right[1]
            # skip and rob children or skip further
            skip = max(left) + max(right)
            return (rob, skip)
        return max(dfs(root))