class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freq_dict = dict(Counter(hand))

        while freq_dict: # still values left
            start = min(freq_dict.keys())
            
            for card in range(start, start + groupSize):
                if card not in freq_dict:
                    return False
                
                freq_dict[card] -= 1
                if freq_dict[card] == 0:
                    del freq_dict[card]
                
        return True

