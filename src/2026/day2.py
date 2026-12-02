from collections import Counter

import util

test_data: str = \
    """rybryb"""

WAYPOINTS = "roygbv"


def task1(input):
    position = 0
    for s in input:
        if s > position % 6:
            position += s - position % 6
        else:
            position += 6 - (position % 6 - s)
    return position


def task2(input):
    long = []
    counts = Counter(input)
    for s in [0, 5, 4, 3, 2, 1]:
        long += [s] * counts.get(s, 0)
    return task1(long)


def parse(data: str):
    prog = [
        WAYPOINTS.index(c) for c in data
    ]
    return prog


def main():
    data: str = util.get(2, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
