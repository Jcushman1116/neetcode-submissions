class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_water = 0 
        for i in range(n):
            for j in range(n):
                width = j - i 
                if heights[i] < heights[j]:
                    length = heights[i]
                else: 
                    length = heights[j]
                area = length * width
                if area > max_water: 
                    max_water = area
        return max_water 