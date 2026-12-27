# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def dfs(cur):
            if cur is None:
                return
            # if val is bigger, go right
            if val > cur.val:
                if cur.right is None:
                    cur.right = TreeNode(val)
                    return
                else:
                    dfs(cur.right)
            # if val is less, go left
            else:
                if cur.left is None:
                    cur.left = TreeNode(val)
                    return
                else:
                    dfs(cur.left)
        if root is None:
            return TreeNode(val)
        dfs(root)
        return root