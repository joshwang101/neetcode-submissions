class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        n, m = len(num1), len(num2)
        res = [0] * (n+m)

        for i in reversed(range(len(num1))):
            for j in reversed(range(len(num2))):
                total = int(num1[i]) * int(num2[j]) + res[i + j + 1]
                res[i + j + 1] = total % 10
                res[i + j] += total // 10

        return "".join(str(digit) for digit in res).lstrip("0")
