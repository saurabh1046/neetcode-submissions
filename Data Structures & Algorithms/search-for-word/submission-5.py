class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        
        n = len(board)
        m = len(board[0])
        def _dfs(o, p, idx): 

            
            
            if idx == len(word): 
                return True

            if o >= n or p >= m or o < 0 or p < 0: 
                return False
            
            if board[o][p] == word[idx]: 
                
                temp = board[o][p]
                board[o][p] = "#"

                next_idx = idx + 1
                output =  _dfs(o+1,p,next_idx) or _dfs(o-1,p,next_idx) or _dfs(o,p+1,next_idx) or _dfs(o,p-1,next_idx)

                board[o][p] = temp
                return output
            return False
        
        for i in range(n): 
            for j in range(m): 

                if _dfs(i,j,0): 
                    return True
        
        return False
                    
                