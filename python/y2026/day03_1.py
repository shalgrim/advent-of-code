import itertools

from coding_puzzle_tools import read_input_lines, Point


def main(lines) -> int:
    tree_points = get_tree_points(lines)

    answer = 0
    for x, y in tree_points:
        # for every tree, find all the trees in the same row and the same column
        # "past" where the current tree is
        same_row = [p for p in tree_points if p.y == y and p.x > x]
        same_column = [p for p in tree_points if p.x == x and p.y > y]

        # for every pairing of those trees, if the distance is the same
        # and the opposite corner is there, too, then we found a square
        for same_row_tree, same_column_tree in itertools.product(same_row, same_column):
            if (
                same_row_tree.x - x == same_column_tree.y - y
                and (same_row_tree.x, same_column_tree.y) in tree_points
            ):
                answer += 1
    return answer


def get_tree_points(lines: list[str]) -> set[Point]:
    tree_points = {
        Point(x, y)
        for y, line in enumerate(lines)
        for x, char in enumerate(line)
        if char == "#"
    }
    return tree_points


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
