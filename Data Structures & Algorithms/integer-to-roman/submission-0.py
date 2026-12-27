class Solution:
    def intToRoman(self, num: int) -> str:
        table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
                (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
                (5, "V"), (4, "IV"), (1, "I")]

        res = []
        for value, symbol in table:
            number, remainder = divmod(num, value)
            res.append(symbol * number)
            num = remainder

        return "".join(res)
