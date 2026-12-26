import itertools
from typing import NamedTuple

from coding_puzzle_tools import read_input_lines, Point


from y2026.day03_1 import get_tree_points


class Vector(NamedTuple):
    dx: int
    dy: int

    @staticmethod
    def from_points(point1: Point, point2: Point) -> Vector:
        return Vector(point2.x - point1.x, point2.y - point1.y)

    def rotate_cw(self) -> Vector:
        return Vector(-self.dy, self.dx)

    def rotate_ccw(self) -> Vector:
        return Vector(self.dy, -self.dx)


def main(lines: list[str]) -> int:
    tree_points = get_tree_points(lines)

    answer = 0
    for start, end in itertools.combinations(sorted(tree_points), 2):
        vector = Vector.from_points(start, end)
        rotated = vector.rotate_cw()

        new_start = Point(end.x + rotated.dx, end.y + rotated.dy)
        new_end = Point(start.x + rotated.dx, start.y + rotated.dy)
        if new_start in tree_points and new_end in tree_points:
            answer += 1

    return answer // 2


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
