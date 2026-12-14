class Node:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        root = Node()

        rows = len(board)
        cols = len(board[0])

        output = []
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        # 1. Build Trie
        for word in words:
            cur = root

            for c in word:
                if c not in cur.children:
                    cur.children[c] = Node()

                cur = cur.children[c]

            cur.word = word

        # 2. DFS through board using Trie
        def dfs(row, col, parent):

            c = board[row][col]

            if c not in parent.children:
                return

            cur = parent.children[c]

            # Found a complete word
            if cur.word:
                output.append(cur.word)
                cur.word = None

            # Mark current cell as visited
            board[row][col] = "#"

            # Explore neighbors
            for dr, dc in dirs:
                nr = row + dr
                nc = col + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != "#" and
                    board[nr][nc] in cur.children):

                    dfs(nr, nc, cur)

            # Backtrack
            board[row][col] = c

            # Trie pruning
            if not cur.children:
                del parent.children[c]

        # 3. Start DFS from every board cell
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return output