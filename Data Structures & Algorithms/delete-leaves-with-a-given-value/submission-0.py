class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        def dfs(cur):
            if cur is None:
                return None

            cur.left = dfs(cur.left)
            cur.right = dfs(cur.right)

            if cur.left is None and cur.right is None and cur.val == target:
                return None

            return cur

        return dfs(root)