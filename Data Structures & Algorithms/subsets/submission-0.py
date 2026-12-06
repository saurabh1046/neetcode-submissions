class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def find_subsets(start,path): 

            res.append(path[:])
            
            for i in range(start, len(nums)):
                path.append(nums[i])
                find_subsets(i + 1, path)
                path.pop()

        find_subsets(0, [])
        return res