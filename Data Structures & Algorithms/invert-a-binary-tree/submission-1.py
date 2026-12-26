# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def swap(cur):
            if cur is None:
                return
            
            cur.left, cur.right = cur.right, cur.left
            swap(cur.left)
            swap(cur.right)
        
        
        swap(root)
        return root