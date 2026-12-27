from typing import List
from collections import Counter


class CountSquares:

    def __init__(self):
        self.points = Counter()

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        px, py = point
        total = 0
        for (x, y), c in self.points.items():
            if abs(x - px) != abs(y - py) or x == px or y == py:
                continue
            total += c * self.points[(x, py)] * self.points[(px, y)]
        return total
