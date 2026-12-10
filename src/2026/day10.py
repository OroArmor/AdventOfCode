import util
from util import *

test_data: str = \
    """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""


@cache
def distance(r, end, spaces):
    return util.dijkstra(
        r,
        lambda r: [(r + d, 1) for d in Direction.values() if r + d in spaces],
        lambda r: r == end
    )[2]


def task1(input):
    mult = 1

    for robots, ends, spaces in input:
        mult *= sum(
            int(distance(r, e, spaces)) for r, e in zip(
                sorted(robots, key=lambda p: p.x),
                sorted(ends, key=lambda e: e.x)
            )
        )

    return mult


def task2(input):
    mult = 1

    for robots, ends, spaces in input:
        def h(points: frozenset[Point], ends: set[Point]) -> float:
            return max(
                distance(r, e, spaces) for r, e in zip(
                    sorted(points, key=lambda p: p.x),
                    sorted(ends, key=lambda e: e.x)
                )
            )

        cf, es, l = util.astar(
            frozenset(robots),
            lambda rs: ((frozenset({(r + d) if r + d in spaces else r for r in rs}), 1.0) for d in Direction.values()),
            lambda rs: rs == ends,
            lambda rs: h(rs, ends)
        )
        mult *= int(l)

    return mult


def parse(data: str):
    lines = util.as_double_lines(data)

    regions = []
    for region in lines:
        robots = set()
        ends = set()
        spaces = set()

        for y, line in enumerate(region.split()):
            for x, c in enumerate(line):
                if c == "@":
                    robots.add(Point(x, y))
                if c == "S":
                    ends.add(Point(x, y))
                if c != "#":
                    spaces.add(Point(x, y))
        regions.append((robots, frozenset(ends), frozenset(spaces)))

    return regions


def main():
    data: str = util.get(10, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
