class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def addWord(self, word):
        curr = self
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            root.addWord(w)

        rows, cols = len(board), len(board[0])
        res, path = set(), set()

        def dfs(r, c, node, word):
            # 1. dead ends
            if (r < 0 or r == rows or c < 0 or c == cols
                    or (r, c) in path
                    or board[r][c] not in node.children):
                return

            # 2. take this cell
            path.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]

            # 3. record, but keep going
            if node.is_word:
                res.add(word)

            # 4. explore neighbours
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)

            # 5. release the cell
            path.remove((r, c))

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root, "")

        return list(res)