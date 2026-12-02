class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        row = len(matrix)
        col = len(matrix[0])

        def countLessEqual(mid):
            i = 0
            j = col-1
            count = 0
            while i<row and j>=0:
                if matrix[i][j] > mid:
                    j -= 1 
                elif matrix[i][j] <= mid:
                    count += j+1 
                    i += 1 
            return count

        low = matrix[0][0]
        high = matrix[row-1][col-1]

        while low<high:
            mid = (low+high)//2

            count = countLessEqual(mid)
            if count < k:
                low = mid+1
            else:
                high = mid

        return high


            