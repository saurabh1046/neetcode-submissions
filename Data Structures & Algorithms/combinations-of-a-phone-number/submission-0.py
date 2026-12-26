class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits: 
            return []
        map = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        res = []
        
        def _dfs(start, path): 

            if start >= len(digits)  : 
                res.append("".join(path))
                return 

            string = map[digits[start]]

            for ch in string: 

                path.append(ch)
                _dfs(start + 1, path)
                path.pop()
                
            
        _dfs(0,[])

        return res




