class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freq_dict = Counter(hand)
        print(freq_dict)
        hand.sort()

        while sum(freq_dict.values()):
            for value in hand:
                if freq_dict[value] == 0:
                    continue
                    
                start = value
                while freq_dict[start - 1]:
                    start -= 1
                
                # now we are starting on the smallest value
                for i in range(groupSize):
                    if freq_dict[start + i] > 0:
                        freq_dict[start + i] -= 1
                    else:
                        return False
        
        return True