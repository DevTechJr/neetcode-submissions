"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if node is None:
            return None
        
        visited = {}
        def dfs(node):

            # 1. Have we already cloned this node?
            if node in visited:
                return visited[node]

            # 2. Create a clone
            clone = Node(node.val)

            # 3. Remember it BEFORE exploring neighbors
            visited[node] = clone

            # 4. Recursively clone all neighbors
            for neigh in node.neighbors:
                clone.neighbors.append(dfs(neigh))

            # 5. Return clone
            return clone
            

        head = dfs(node)
        return head