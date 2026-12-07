from z3 import Solver, z3

import util
from util import *

test_data: str = \
    """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def task1(input):
    m = input.model()
    sx, sy = get_syms("SHOVEL")
    return f"{m[sx]},{m[sy]}"


def task2(input):
    m = input.model()
    sx, sy = get_syms("X")
    return f"{m[sx]},{m[sy]}"


@cache
def get_syms(name: str):
    return z3.Real(f"{name}x"), z3.Real(f"{name}y")


def parse(data: str):
    lines = util.as_lines(data)

    s = Solver()

    for line in lines:
        if "at" in line:
            name, p = line.split(" is at ")
            x, y = util.as_csv_of_ints(p)
            sx, sy = get_syms(name)
            s.add(sx == x)
            s.add(sy == y)
        elif "from" in line:
            name, r = line.split(" is ")
            p, rel = r.split(" from ")
            sx, sy = get_syms(name)
            rx, ry = get_syms(rel)
            dx, dy = util.as_csv_of_ints(p.replace("+", ""))

            s.add(sx == rx + dx)
            s.add(sy == ry + dy)
        else:
            n, _, _, a, _, b = line.split()
            nx, ny = get_syms(n)
            ax, ay = get_syms(a)
            bx, by = get_syms(b)

            s.add(nx * 2 == (ax + bx))
            s.add(ny * 2 == (ay + by))

    if s.check() == "unsat":
        raise Exception("no solution")

    return s


def main():
    data: str = util.get(7, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
