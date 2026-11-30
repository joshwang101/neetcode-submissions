class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x,y,z = 0,0,0

        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            else:
                if t[0] == target[0]:
                    x = 1
                if t[1] == target[1]:
                    y = 1
                if t[2] == target[2]:
                    z = 1
        res = x+y+z
        return True if res == 3 else False
