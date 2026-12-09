class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        def _dfs(start, path, curr_sum): 

            if curr_sum == target: 
                res.append(path[:])
                return 
           
            for i in range(start, len(nums)): 
                
                if curr_sum + nums[i] > target:
                    break
                path.append(nums[i])
                _dfs(i, path, curr_sum + nums[i])

                path.pop()
                

        _dfs(0, [],0)
        return res
                