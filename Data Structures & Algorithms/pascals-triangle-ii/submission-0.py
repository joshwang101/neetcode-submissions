class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        if rowIndex == 0:
            return [1]

        triangle = [[1]]
      
        for row in range(rowIndex):
            start = [1]
            
            prev_row = triangle[-1]
            for i in range(len(prev_row) - 1):
                start.append(prev_row[i] + prev_row[i + 1])
            
            start.append(1)
            triangle.append(start)
        
        return triangle[-1]
        
