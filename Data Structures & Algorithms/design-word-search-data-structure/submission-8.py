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
        
        def dfs(curr, i) -> bool:
            
            if i == len(word):
                return curr.isEnd

            if word[i] != ".":
                if word[i] not in curr.children:
                    return False
            else:
                for child in curr.children.values():
                    if dfs(child, i+1):
                        return True
                return False

            return dfs(curr.children[word[i]], i+1)

        return dfs(self.root, 0)
