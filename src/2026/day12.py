import math
from collections import defaultdict

import util
from util import *
import numpy as np

test_data: str = \
    """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""


def task1(input):
    rooms, size = input

    @cache
    def entrances(depth: int) -> set[Point]:
        if depth == 0:
            return {
                Point(0, size // 2),
                Point(size - 1, size // 2),
                Point(size // 2, 0),
                Point(size // 2, size - 1),
            }
        else:
            e = set()
            for x in range(size // 2, size ** (depth + 1), size):
                e.add(Point(x, 0))
                e.add(Point(x, size ** (depth + 1) - 1))
                e.add(Point(0, x))
                e.add(Point(size ** (depth + 1) - 1, x))

            return e

    @cache
    def solve(room: str, depth: int) -> dict[Point, dict[Point, int]]:
        if depth == 0:
            exits = defaultdict(dict)
            for e in entrances(0):
                seen = {e}
                to_add = [(e, 0)]
                while to_add:
                    p, cost = to_add.pop(0)

                    for d in Direction.values():
                        n = p + d
                        if n in rooms[room][1] and n not in seen:
                            seen.add(n)
                            to_add.append((n, cost + 1))
                            if n.x == size // 2 and (n.y == 0 or n.y == size - 1) or n.y == size // 2 and (n.x == 0 or n.x == size - 1):
                                exits[e][n] = cost + 1

            return exits
        else:
            costs = {}
            for y in range(size):
                for x in range(size):
                    costs[Point(x, y)] = solve(
                        rooms[room][0][Point(x, y)],
                        depth - 1
                    )

            edges = defaultdict(dict)
            for p, cs in costs.items():
                p = p * (size ** depth)
                for s, ns in cs.items():
                    if s.x == 0:
                        if p.x != 0:
                            edges[p + s][p + s + Direction.LEFT] = 1
                    elif s.x == (size ** depth) - 1:
                        if p.x != size ** (depth + 1) - 1:
                            edges[p + s][p + s + Direction.RIGHT] = 1
                    elif s.y == 0:
                        if p.y != 0:
                            edges[p + s][p + s + Direction.DOWN] = 1
                    elif s.y == (size ** depth) - 1:
                        if p.y != size ** (depth + 1) - 1:
                            edges[p + s][p + s + Direction.UP] = 1

                    for n, c in ns.items():
                        edges[p + s][p + n] = c

            # for s, ns in edges.items():
            #     for n, c in ns.items():
            #         print(f"\"{s}\" -> \"{n}\"[label=\"{c}\"];")

            exits = defaultdict(dict)
            for s in edges.keys():
                if s.x == 0 or s.x == size ** (depth + 1) - 1 or s.y == 0 or s.y == size ** (depth + 1) - 1:
                    seen = {s}
                    to_add = [(s, 0)]
                    while to_add:
                        p, cost = to_add.pop(0)

                        for n, c in edges[p].items():
                            if n not in seen and n in edges:
                                seen.add(n)
                                to_add.append((n, cost + c))
                                if n.x == 0 or n.x == size ** (depth + 1) - 1 or n.y == 0 or n.y == size ** (depth + 1) - 1:
                                    exits[s][n] = cost + c

            return exits

    return next(iter(next(iter(solve("T", 9).values())).values()))


def parse(data: str):
    lines = data.split("\n\n\n")

    rooms = {}

    for room in lines:
        name, rec, mund = room.split("\n\n")

        name = name.split("\"")[1]

        recursive = {}
        for y, l in enumerate(rec.split("\n")):
            for x, c in enumerate(l):
                recursive[Point(x, y)] = c

        mundane = set()
        for y, l in enumerate(mund.split("\n")):
            for x, c in enumerate(l):
                if c == ".":
                    mundane.add(Point(x, y))

        rooms[name] = (recursive, mundane)

    return rooms, math.isqrt(len(recursive))


def main():
    data: str = util.get(12, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))


if __name__ == "__main__":
    main()
