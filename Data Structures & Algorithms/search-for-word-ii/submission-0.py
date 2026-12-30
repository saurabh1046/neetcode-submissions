class TrieNode:    
    def __init__ (self): 
        self.children = {}
        self.is_end = False

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        root = TrieNode()

        for word in words: 
            node = root
            for ch in word : 
                if ch not in node.children : 
                    node.children[ch] = TrieNode()

                node = node.children[ch]
            node.is_end = True
        
        res = set()

        def _dfs(i, j, node, path): 

            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return

            if board[i][j] in node.children : 

                tmp = board[i][j] 
                board[i][j] = "#"
                path.append(tmp)

                next_node = node.children[tmp]

                if next_node.is_end: 
                    res.add("".join(path))
                    

                _dfs(i + 1 , j , next_node , path)
                _dfs(i - 1, j, next_node , path) 
                _dfs(i , j - 1 , next_node, path) 
                _dfs(i , j + 1 , next_node , path)
                
                board[i][j] = tmp 
                path.pop()

            return 
            
        for i in range(len(board)): 
            for j in range(len(board[0])): 
                if board[i][j] in root.children: 
                    _dfs(i,j,root,[])
                
        
        return list(res)
        




