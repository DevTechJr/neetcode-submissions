# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        results = []
        q = deque()
        if root is None:
            return []
        
        q.append(root)
        while len(q) > 0:
            level = []
            for _ in range(len(q)):
                temp = q.popleft()
                level.append(temp.val)
                if temp.left is not None:
                    q.append(temp.left)
                if temp.right is not None:
                    q.append(temp.right)
            results.append(level)
        return results

        