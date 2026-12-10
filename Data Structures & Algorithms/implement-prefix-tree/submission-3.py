class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        l = len(word)
        for i in range(0, l):
            c = word[i]
            if c not in curr.children:
                child = TrieNode()
                curr.children[c] = child
            
            curr = curr.children[c]
        curr.isEnd = True
    def search(self, word: str) -> bool:
        curr = self.root
        l = len(word)
        for i in range(0, l):
            c = word[i]
            if c not in curr.children:
                return False
            
            curr = curr.children[c]
        
        return curr.isEnd

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        l = len(prefix)
        for i in range(0, l):
            c = prefix[i]
            if c not in curr.children:
                return False
            
            curr = curr.children[c]
        
        return True
        
        