class TrieNode:
    def __init__(self):
        self.isEnd = False
        self.children = {}
class PrifixTree:
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word: str):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isEnd = True
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        pt = PrifixTree()
        ROW, COL = len(board), len(board[0])

        for word in words:
            pt.addWord(word)
        res = []

        def dfs(curr: TrieNode, r: int, c:int, path: str):
            if r < 0 or c < 0 or r == ROW or c == COL or board[r][c] == "#":
                return

            if board[r][c] not in curr.children:
                return
            
            child = curr.children[board[r][c]]

            if child.isEnd == True:
                res.append(path + board[r][c])
                child.isEnd = False
            
            temp = board[r][c]
            board[r][c] = "#"

            dfs(child, r-1, c, path + temp)
            dfs(child, r+1, c, path + temp)
            dfs(child, r, c-1, path + temp)
            dfs(child, r, c+1, path + temp)

            board[r][c] = temp

        
        for r in range(ROW):
            for c in range(COL):
                    dfs(pt.root, r, c, "")

        return res
