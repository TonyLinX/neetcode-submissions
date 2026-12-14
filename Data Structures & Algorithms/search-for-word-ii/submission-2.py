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
        """
        * 題目: 給你一個2D grid，再給 words，回傳 出現在 grid 上面的 word。
        * 想法: 最暴力的解法，就是每一格都去看 words 有沒有一樣的東西，但這樣時間複雜度會非常高。
        所以我們可以先把 words 變成一顆字典樹。起頭是從 每一格grid 先判定在目前的字典樹頭沒有這個 children，有就可以從這裡格遞迴下去。
        走過就要標記，然後記錄目前現在累積的字串，然後檢查isEnd，如果是就把累積的字串加入到答案裡面，然後繼續去做移動。移動的方式也是上下左右，
        但是有條件的，上下左右的字母必須出現在目前curr trie node 的 children 裡面。
        """
        pt = PrefixTree()
    
        for word in words:
            pt.addword(word)

        ROW, COL = len(board), len(board[0])
        res = []

        def dfs(r: int, c: int, curr:Optional[TrieNode], path: str):
            nonlocal res, board

            if r < 0 or c < 0 or r == ROW or c == COL:
                return
            if board[r][c] not in curr.children:
                return
            if board[r][c] == ".":
                return

            # 往下一格走
            nxt_char = board[r][c]
            nxt = curr.children[nxt_char]

            # 判斷是否是答案 並且避免重複 word
            if nxt.isEnd:
                res.append(path + nxt_char)
                nxt.isEnd = False

            # 記錄這格原本長什麼樣子記得要恢復
            temp = board[r][c]
            board[r][c] = "."
            
            # 遞迴下去(上右下左)
            dfs(r-1, c, nxt, path + nxt_char)
            dfs(r, c+1, nxt, path + nxt_char)
            dfs(r+1, c, nxt, path + nxt_char)
            dfs(r, c-1, nxt, path + nxt_char)
            board[r][c] = temp


        for r in range(ROW):
            for c in range(COL):
                dfs(r, c, pt.root, "")

        return res


