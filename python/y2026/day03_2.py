import itertools
from collections import defaultdict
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

    # organize each pair of trees by vector
    vectors: dict[Vector, list[tuple[Point, Point]]] = defaultdict(list)
    for point_pair in itertools.combinations(tree_points, 2):
        # sorting makes it so these original vectors' dx will always be >=0
        p0, p1 = sorted(point_pair)
        vector = Vector.from_points(p0, p1)
        vectors[vector].append((p0, p1))

    # TO LEARN: I use this to dedup but there's probably a smarter way to count
    # once
    squares = set()

    for vector, edges in vectors.items():
        cw = vector.rotate_cw()
        ccw = vector.rotate_ccw()
        for edge in edges:
            start, end = edge
            for rotated in [cw, ccw]:
                new_start = Point(end[0] + rotated.dx, end[1] + rotated.dy)
                new_end = Point(new_start[0] - vector.dx, new_start[1] - vector.dy)
                if (new_start, new_end) in edges or (new_end, new_start) in edges:
                    sorted_candidate = tuple(sorted([start, end, new_start, new_end]))
                    squares.add(sorted_candidate)
    return len(squares)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
