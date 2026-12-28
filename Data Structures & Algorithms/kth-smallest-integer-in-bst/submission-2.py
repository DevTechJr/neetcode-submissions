# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import heapq

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        def dfs(cur):
            if cur == None:
                return
            res.append(cur.val)
            dfs(cur.left)
            dfs(cur.right)
        
        dfs(root)
        heap_res = heapq.heapify(res)
        for i in range(k):
            num = heapq.heappop(res)
            if i == k-1:
                return num
            else:
                continue
