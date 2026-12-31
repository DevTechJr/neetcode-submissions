class Solution:
    def isSubtree(self, root, subRoot):

        def isSame(a, b):
            # Both are empty
            if not a and not b:
                return True

            # Only one is empty
            if not a or not b:
                return False

            # Values must match
            if a.val != b.val:
                return False

            # Both left and right subtrees must match
            return isSame(a.left, b.left) and isSame(a.right, b.right)

        def dfs(node):
            if not node:
                return False

            # Try matching the trees at this node
            if isSame(node, subRoot):
                return True

            # Otherwise, search both children
            return dfs(node.left) or dfs(node.right)

        return dfs(root)