class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        total = 0

        while n != 1:
            if n in seen:
                return False
            seen.add(n)

            total = 0
            for digit in str(n):
                digit = int(digit)
                total += (digit * digit)
            print(total)
            n = total

        return True
            