from collections import Counter

from more_itertools.recipes import take

import util
from util import *

test_data: str = \
    """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def task1(input):
    return reduce(int.__mul__, map(lambda v: v[0], Counter(input).most_common(3)), 1)


def task2(input):
    return reduce(int.__mul__, map(lambda v: v[0], take(3, reversed(Counter(input).most_common()))), 1)


def parse(data: str):
    lines = util.as_lines_of_int(data)
    return lines


def main():
    data: str = util.get(1, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
