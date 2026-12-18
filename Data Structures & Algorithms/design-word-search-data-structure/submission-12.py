class TrieNode:
    def __init__(self):
        self.isEnd = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

        curr.isEnd = True

    def search(self, word: str) -> bool:
        
        n = len(word)
        
        def dfs(curr: Optional[TrieNode], i:int) -> bool:
            if i == n:
                return curr.isEnd

            if curr == None:
                return False

            if word[i] != ".":
                if word[i] not in curr.children:
                    return False

                return dfs(curr.children[word[i]], i+1)
            else:
                for child in curr.children.values():
                    if dfs(child, i+1):
                        return True
                return False

        return dfs(self.root, 0)



