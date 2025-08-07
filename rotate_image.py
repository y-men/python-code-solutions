"""
Transpose , reverse rows
Time (O(n^2))
Space (O(1))
"""


from typing import List
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        #transpose
       # flipped =  set()
        x = len(matrix)
        for i in range(x):
            for j in range(i,x):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
        #reverse rows                    
        for i in range(len( matrix)):
            matrix[i] = matrix[i][::-1]
            

if __name__ == "__main__":
    m = [[1,2,3],[4,5,6],[7,8,9]]
    print(m)
    Solution().rotate(m)
    print(m)