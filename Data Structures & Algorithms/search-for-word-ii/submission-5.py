class TrieNode:
    def __init__(self):
        self.isEnd = False
        self.children = {}

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def addword(self, word: str):
        curr = self.root
        
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

        curr.isEnd = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        pt = PrefixTree()
        for word in words:
            pt.addword(word)

        res = []

        ROW = len(board)
        COL = len(board[0])

        def dfs(r: int, c: int, curr: TrieNode, path: str) -> None:
            if r < 0 or c < 0 or r == ROW or c == COL:
                return 
            if board[r][c] not in curr.children:
                return
            if board[r][c] == "#":
                return
            
            nxt_char = board[r][c]
            nxt_child = curr.children[nxt_char]

            if nxt_child.isEnd:
                res.append(path+nxt_char)
                nxt_child.isEnd = False
            
            temp = board[r][c]
            board[r][c] = "#"

            dfs(r-1, c, nxt_child, path+nxt_char)
            dfs(r+1, c, nxt_child, path+nxt_char)
            dfs(r, c-1, nxt_child, path+nxt_char)
            dfs(r, c+1, nxt_child, path+nxt_char)

            board[r][c] = temp


        for r in range(ROW):
            for c in range(COL):
                dfs(r, c, pt.root, "")

        return res

