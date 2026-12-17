class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        
        def _dfs(path,open_cnt, close_cnt): 

            if len(path) == n*2 : 
                res.append("".join(path))
                return 
            
            if open_cnt < n : 

                path.append("(")
                _dfs(path,open_cnt + 1, close_cnt)
                path.pop()

            
            if close_cnt < open_cnt:
                
                path.append(")")
                _dfs(path, open_cnt,close_cnt +1)
                path.pop()

               
            
        _dfs([],0,0)
            
        return res

            

            
            
            


            
            
        