class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = []
        nums = sorted(nums)
        n = len(nums)

        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n): 
                    if nums[i] + nums[j] + nums[k] == 0:
                        triple = [nums[i],nums[j],nums[k]] 
                        if triple in results:
                            continue
                        else: 
                            results.append(triple)
        return results

