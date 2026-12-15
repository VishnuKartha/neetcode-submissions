"""
Input: matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10

Output: true
<------------

[1 ,2 , 4, 8]  |
[10,11,12,13]. |
[14,20,30,40]. V

[1,1] = 5
5 // 4 = 1
5 % 4 = 1

[2,3] = 11
9 / 4 = 2 
9 % 4 =  1
11 // 4 = 2
11 // 3 = 3

O(m + n)

"""
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        L = 0 
        R = (rows * cols)  - 1
        while L <= R:
            mid = (L + R) // 2
            currRow = mid // cols
            currCol = mid % cols
            if target > matrix[currRow][currCol]:
                L = mid + 1
            elif target < matrix[currRow][currCol]:
                R = mid - 1
            else:
                return True
        return False



        