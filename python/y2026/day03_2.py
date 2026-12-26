import itertools
from collections import defaultdict

from coding_puzzle_tools import read_input_lines, Point

from y2026.day03_1 import get_tree_points


class Vector:
    # This is wrong I need to create a from_points method or something
    def __init__(self, dx: int, dy: int):
        self.dx = dx
        self.dy = dy

    @staticmethod
    def from_points(point1: Point, point2: Point):
        return Vector(point2.x - point1.x, point2.y - point1.y)

    def __hash__(self):
        return hash((self.dx, self.dy))

    def rotate_cw(self) -> Vector:
        return Vector(-self.dy, self.dx)

    def rotate_ccw(self) -> Vector:
        return Vector(self.dy, -self.dx)

    # TO LEARN: Why yellow squiggle
    def __eq__(self, other):
        # TO LEARN: Could I make easier by implementing unpacking?
        # Should I make Vectors namedtuples? But they have other functionality
        if isinstance(other, Vector):
            # TO LEARN: Do I need parens?
            return (self.dx, self.dy) == (other.dx, other.dy)
        return self.dx, self.dy == other[0], other[1]


def main(lines: list[str]) -> int:
    tree_points = get_tree_points(lines)

    # organize each pair of trees by vector
    # TO LEARN: May want to create abstraction for vector
    # TO LEARN: Why is tooling showing this as [Unknown, list]
    vectors = defaultdict(list)
    for point_pair in itertools.combinations(tree_points, 2):
        # sorting makes it so our vectors' dx will always be >=0
        p0, p1 = sorted(point_pair)
        vector = Vector.from_points(p0, p1)
        vectors[vector].append((p0, p1))

    # TO LEARN: I use this to dedup but there's probably a smarter way to count once
    squares = set()

    for vector, pairs in vectors.items():
        # TO LEARN: There's got to be a smarter way to do this
        # especially since I know I'll never have a negative x for my vectors
        for pair1, pair2 in itertools.combinations(pairs, 2):
            # TO LEARN: abstract this
            sorted_candidate = tuple(sorted([pair1[0], pair1[1], pair2[0], pair2[1]]))

            # debugging block for example 16
            # if sorted_candidate in [
            #     ((0, 2), (1, 4), (2, 1), (3, 3)),
            #     ((0, 2), (2, 0), (2, 4), (4, 2)),
            #     ((1, 1), (1, 4), (4, 1), (4, 4)),
            #     ((1, 2), (2, 0), (3, 3), (4, 1)),
            #     ((2, 1), (3, 0), (3, 2), (4, 1)),
            # ]:
            #     print("here")

            # Next: What am I doing here and how do I get these to be Vectors?
            # It's basically creating a vector by pairing up the other points in the pair that
            # don't contribute to the vector equality that got us here?
            # if (pair2[0][0] - pair1[0][0], pair2[0][1] - pair1[0][1]) in [
            if (Vector.from_points(pair1[0], pair2[0])) in [
                vector.rotate_ccw(),
                vector.rotate_cw(),
            ]:
                squares.add(sorted_candidate)
    return len(squares)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
