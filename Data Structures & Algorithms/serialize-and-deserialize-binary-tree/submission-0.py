class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:

        res = []

        def dfs(node):
            if not node:
                res.append("N")
                return

            res.append(str(node.val))

            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return ",".join(res)


    def deserialize(self, data: str) -> Optional[TreeNode]:

        values = data.split(",")
        self.i = 0

        def dfs():

            if values[self.i] == "N":
                self.i += 1
                return None

            node = TreeNode(int(values[self.i]))
            self.i += 1

            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()