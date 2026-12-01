class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        """
        you can only start where gas[i] is greater than the cost[i]
        """
        if sum(cost) > sum(gas):
            return -1

        total = 0
        start = 0
        for i in range(len(gas)):
            total += gas[i]

            if total < cost[i]:
                start = i + 1
                total = 0
                continue
            
            total -= cost[i]
        
        return start