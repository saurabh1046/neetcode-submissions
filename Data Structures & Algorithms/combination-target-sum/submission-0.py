class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        def _dfs(start, path, sum): 

            if sum > target: 
                return 
            if sum == target: 
                res.append(path[:])
                return 
           
            for i in range(start, len(nums)): 

                path.append(nums[i])
                _dfs(i, path, sum + nums[i])

                path.pop()
                

        _dfs(0, [],0)
        return res
                