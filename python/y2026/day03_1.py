from coding_puzzle_tools import read_input_lines


def main(lines) -> int:
    tree_points = set()
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "#":
                tree_points.add((x, y))

    answer = 0
    for x, y in sorted(list(tree_points), key=lambda t: (t[0], t[1])):
        matching_x = [p for p in tree_points if p[1] == y and p[1] > x]
        matching_y = [p for p in tree_points if p[0] == x and p[0] > y]
        for p1 in matching_x:
            for p2 in matching_y:  # TO LEARN: There has to be an itertools for this
                if (p1[0], p2[1]) in tree_points:
                    answer += 1
    return answer


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
