class Solution:
    def maxScore(self, s: str) -> int:
        max_score = 0

        left_score = [0] * len(s)
        left = 0
        right_score = [0] * len(s)
        right = 0
        
        for i in range(len(s)):
            if int(s[i]) == 0:
                left += 1
            left_score[i] += left
        for i in reversed(range(len(s))):
            if int(s[i]) == 1:
                right += 1
            right_score[i] += right
        
        print(left_score)
        print(right_score)

        for i in range(len(s) - 1):
            score = left_score[i] + right_score[i + 1]

            max_score = max(max_score, score)
        
        return max_score