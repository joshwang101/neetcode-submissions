class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        res = 0
        curSum = 0
        for i in range(len(gas)):
            curSum += gas[i]
            curSum -= cost[i]
            
            if curSum < 0: # impossible to start here
                res = i + 1
                curSum = 0

        return res