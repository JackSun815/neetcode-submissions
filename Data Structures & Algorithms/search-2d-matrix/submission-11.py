class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rLeft, rRight = 0, len(matrix) - 1 
        while rLeft <= rRight:
            midR = (rRight-rLeft) // 2 + rLeft  
            if target >= matrix[midR][0] and target <= matrix[midR][-1]:
                # Target is in this row 
                left, right = 0, len(matrix[midR]) - 1 
                while left <= right:
                    midC = (right - left) // 2 + left 
                    if target == matrix[midR][midC]:
                        return True 
                    elif target > matrix[midR][midC]:
                        left = midC + 1 
                    else:
                        right = midC - 1 
                return False 
            # Target is less  
            elif target < matrix[midR][0]:
                rRight = midR - 1  
            # Target is greater
            else:
                rLeft = midR + 1
        return False 
            