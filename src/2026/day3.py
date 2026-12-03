import util
from util import *

test_data: str = \
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""


def task1(input):
    total = 0
    for y, hashes in input.items():
        for s, s2 in itertools.combinations(hashes, 2):
            d = s2 - s
            if (y + d) in input and s in input[y + d] and s2 in input[y + d]:
                total += 1
    return total


def task2(input):
    total = 0
    for y in input:
        for y2 in input:
            if y2 >= y:
                dy = y2 - y
                for h in input[y]:
                    if dy <= h:
                        for h2 in input[y2]:
                            if h < h2:
                                dx = h2 - h
                                if (h2 - dy) in input.get(y2 + dx, []) and (h - dy) in input.get(y + dx, []):
                                    total += 1
    return total


def parse(data: str):
    lines = util.as_lines(data)

    points = {}
    for y, line in enumerate(lines):
        if "#" in line:
            points[y] = {x for x, c in enumerate(line) if c == "#"}

    return points


def main():
    data: str = util.get(3, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
