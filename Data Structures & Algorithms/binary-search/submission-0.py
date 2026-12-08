class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        if target not in nums: 
            return -1 
        else: 
            for i in range(n):
                if nums[i] == target:
                    return i 
        
           