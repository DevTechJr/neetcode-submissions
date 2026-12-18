
from collections import defaultdict

class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        x1, y1 = point
        total = 0

        for (x2, y2), freq in self.points.items():

            if x1 != x2 or y1 == y2:
                continue

            d = abs(y2 - y1)

            total += (
                freq
                * self.points.get((x1 + d, y1), 0)
                * self.points.get((x1 + d, y2), 0)
            )

            total += (
                freq
                * self.points.get((x1 - d, y1), 0)
                * self.points.get((x1 - d, y2), 0)
            )

        return total
