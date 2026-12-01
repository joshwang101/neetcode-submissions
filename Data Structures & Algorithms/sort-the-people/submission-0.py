class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        mappings = {}
        for i in range(len(names)):
            mappings[heights[i]] = names[i]
        
        sorted_heights = sorted(heights, reverse=True)

        res = []
        for height in sorted_heights:
            res.append(mappings[height])
        
        return res