import itertools

from coding_puzzle_tools import read_input_lines, Point


def main(lines) -> int:
    tree_points = get_tree_points(lines)

    answer = 0
    for x, y in tree_points:
        same_row = [p for p in tree_points if p.y == y and p.x > x]
        same_column = [p for p in tree_points if p.x == x and p.y > y]
        for p1, p2 in itertools.product(same_row, same_column):
            if p1.x - x == p2.y - y and (p1.x, p2.y) in tree_points:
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
