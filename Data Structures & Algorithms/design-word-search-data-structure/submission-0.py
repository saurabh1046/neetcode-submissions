class TrieNode: 
    def __init__(self): 
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:

        node = self.root

        for ch in word: 
            if ch not in node.children : 

                node.children[ch] = TrieNode()

            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:


        def _dfs(idx, node): 

            if idx == len(word): 
                return node.is_end
            

            ch = word[idx]

            if ch == ".": 
                for child in node.children.values(): 
                    if _dfs(idx + 1, child): 
                        return True
                    
                return False 
            
            if ch not in node.children: 
                return False 

            return _dfs(idx + 1 , node.children[ch])

            
        
        return _dfs(0, self.root)

            

                
        
