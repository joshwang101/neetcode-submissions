class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        cur_max = -1

        for i in reversed(range(len(arr))):
            original = arr[i]
            
            arr[i] = cur_max
            
            cur_max = max(cur_max, original)
        
        return arr

            
