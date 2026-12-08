class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)): 
            # len(matrix[0]) represents the len of the first row
            # where matrix[0] = [1,2,4,8]
            for j in range(len(matrix[0])): 
                if matrix[i][j] == target: 
                    return True
        return False