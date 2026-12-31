class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        result = [[1]]

        for i in range(rowIndex):
            row = [1]
            i = 0
            j = 1 
            while j < len(result[-1]):
                prev = result[-1]
                sum = prev[i] + prev[j]
                row.append(sum)
                i += 1
                j += 1
            row.append(1)
            result.append(row)
        return result[-1]