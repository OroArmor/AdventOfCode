import functools
import math
from collections import defaultdict

import util
from util import *

test_data: str = \
    """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def task1(input: dict[int, set[int]]):
    corner = None

    for light in input.keys():
        if len(input[light]) == 2:
            corner = light
            break

    seen = set()

    steps = int(math.sqrt(len(input))) // 2

    for _ in range(steps):
        seen.add(corner)
        sur = input[corner].difference(seen)
        a, b = sur
        seen.add(a)
        seen.add(b)
        corner = next(iter(input[a].intersection(input[b]).difference(seen)))

    return corner


def task2(input):
    corner = None

    for light in input.keys():
        if len(input[light]) == 2:
            corner = light
            break

    up, left = input[corner]
    grid = {
        corner: Point(0, 0),
        up: Point(1, 0),
        left: Point(0, 1),
    }

    can_add = functools.reduce(set.union, [set(input[k]) for k in grid.keys()])
    while len(grid) < len(input):
        next_can_add = set()

        for a in can_add:
            n = [v for v in input[a] if v in grid]
            next_can_add |= {v for v in input[a] if v not in grid}

            if len(n) == 1:
                e = grid[n[0]]
                grid[a] = Point(e.x + e.x // max(1, e.x), e.y + e.y // max(1, e.y))
            elif len(n) == 2:
                n0 = grid[n[0]]
                n1 = grid[n[1]]

                p = n0 + Direction.UP
                if n1.manhattan(p) != 1:
                    p = n0 + Direction.RIGHT
                grid[a] = p

        can_add = next_can_add

    anchors = {
        1: Point(47, 30),
        2: Point(29, 59),
        3: Point(56, 35),
    }

    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):

                def transform(p):
                    x, y = p
                    if swap:
                        x, y = y, x
                    return Point(sx * x, sy * y)

                t = anchors[1] - transform(grid[1])

                def position(node):
                    return transform(grid[node]) + t

                if all(position(i) == p for i, p in anchors.items()):
                    p2026 = position(2026)
                    return f"{p2026.x},{p2026.y}"


def parse(data: str):
    lines = util.as_lines(data)

    lights = defaultdict(set)

    for line in lines:
        l, ls = line.split("-")
        ls = util.as_csv_of_ints(ls)

        lights[int(l)] |= set(ls)
        for l2 in ls:
            lights[l2].add(int(l))

    return lights


def main():
    data: str = util.get(6, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
