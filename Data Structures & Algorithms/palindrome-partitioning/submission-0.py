class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []


        def is_palindrome(st): 

            i , j = 0, len(st)-1 
            while i <= j :
                if st[i] != st[j]: 
                    return False 
                i +=1 
                j -=1 
            
            return True

        def _dfs(start, path): 

            if start >= len(s): 
                res.append(path[:])

            for i in range(start, len(s)): 

                peice = s[start : i+1]

                if is_palindrome(peice): 

                    path.append(peice)

                    _dfs(i+1, path)

                    path.pop()


            
        
        _dfs(0,[])
        print(res)
        return res 




