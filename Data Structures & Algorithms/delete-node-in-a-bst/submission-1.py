class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        def dfs(cur, target):
            if cur is None:
                return None

            if target < cur.val:
                cur.left = dfs(cur.left, target)

            elif target > cur.val:
                cur.right = dfs(cur.right, target)

            else:
                # Case 1: No left child
                if cur.left is None:
                    return cur.right

                # Case 2: No right child
                if cur.right is None:
                    return cur.left

                # Case 3: Two children
                successor = cur.right

                while successor.left:
                    successor = successor.left

                cur.val = successor.val

                # Delete the original successor
                cur.right = dfs(cur.right, successor.val)

            return cur

        return dfs(root, key)