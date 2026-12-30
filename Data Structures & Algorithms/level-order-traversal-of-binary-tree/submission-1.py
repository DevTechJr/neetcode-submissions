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
            temp = []
            temp2 = []
            while len(q) > 0:
                a = q.popleft()
                temp.append(a.val)
                if a.left is not None:
                    temp2.append(a.left)
                if a.right is not None:
                    temp2.append(a.right)
            results.append(temp)
            for val in temp2:
                q.append(val)
        return results
