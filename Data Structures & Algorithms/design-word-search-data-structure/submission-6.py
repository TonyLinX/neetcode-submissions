class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        l = len(word)

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isEnd = True

    def search(self, word: str) -> bool:
        
        l = len(word)
        def dfs(curr, i) -> bool:
            nonlocal l
            if i == l:
                return curr.isEnd

            c = word[i]

            if c == ".":
                for child in curr.children.values():
                    if dfs(child, i+1):
                        return True
                return False
            else:
                if c not in curr.children:
                    return False

                return dfs(curr.children[c], i+1)
            

        return dfs(self.root, 0)
        
