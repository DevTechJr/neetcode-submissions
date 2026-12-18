class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        res = [root.val]

        def dfs(node):
            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            # Best path passing THROUGH this node
            res[0] = max(res[0], node.val + left + right)

            # Best single-branch path to parent
            return node.val + max(left, right)

        dfs(root)
        return res[0]