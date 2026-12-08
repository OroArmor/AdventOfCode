import math
import util

test_data: str = \
    """Seed: abcde
Password start: 60
Password length: 8"""


def find_loc(p: int, pw: int) -> int:
    if p <= pw:
        return p

    n = math.ceil((math.sqrt(1 + 8 * (p - pw)) - 1) / 2.0)
    next_pos = n - p + (n * (n - 1)) // 2 + pw + n
    return find_loc(next_pos, pw)


def task1(input):
    pw, s, l = input
    return "".join((pw[find_loc(i, len(pw)) - 1] for i in range(s, s + l)))


def task2(input):
    pw, s, l = input
    return task1([pw, s + 100000000000000, l])


def parse(data: str):
    lines = util.as_lines(data)
    lines = [line.split()[-1] for line in lines]
    lines = [int(line) if line.isdigit() else line for line in lines]
    return lines


def main():
    data: str = util.get(8, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
