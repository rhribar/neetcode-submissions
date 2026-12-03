
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root

        for char in word:
            i = ord(char) - ord("a")

            if node.children[i] == None:
                node.children[i] = TrieNode()

            node = node.children[i]
        
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root

        for char in word:
            i = ord(char) - ord("a")

            if node.children[i] == None:
                return False

            node = node.children[i]
        
        return node.is_end
        
    def startsWith(self, prefix: str) -> bool:
        node = self.root

        for char in prefix:
            i = ord(char) - ord("a")

            if node.children[i] == None:
                return False
                
            node = node.children[i]

        return True
        
        