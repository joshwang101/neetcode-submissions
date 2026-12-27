from typing import List
from bisect import bisect_left


class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res = []
        prefix = ""
        i = 0

        for c in searchWord:
            prefix += c
            i = bisect_left(products, prefix, i)
            res.append([word for word in products[i:i + 3] if word.startswith(prefix)])

        return res
