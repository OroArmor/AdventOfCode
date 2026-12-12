import util
from util import *

test_data: str = \
    """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""


def task1(input):
    acc = 2026
    for line in input:
        line = line[6:]

        if "if" in line:
            line, ifs = line.split(" if ")
            a, c, b = ifs.split()

            if a == "acc":
                a = acc
                b = int(b)
            else:
                a = int(a)
                b = acc

            if c == "<":
                ifs = a < b
            else:
                ifs = a > b

        else:
            ifs = True

        a, o, b = line.split()

        if a == "acc":
            a = acc
            b = int(b)
        else:
            a = int(a)
            b = acc

        if ifs:
            if o == "+":
                acc = a + b
            elif o == "-":
                acc = a - b

    return acc


# from line_profiler_pycharm import profile

# @profile
def task2(input):
    accs = [Range(2026, 2026, inclusive=True)]
    for line in reversed(input):
        line = line[6:]

        new_accs = []
        if "if" in line:
            line, ifs = line.split(" if ")
            a, c, b = ifs.split()
            bc = int(b)

            for acc in accs:
                a, o, b = line.split()
                mapped = map_range(acc, a, o, b)

                if c == ">":
                    if acc.end - 1 <= bc:
                        new_accs.append(acc)
                    elif acc.start > bc:
                        pass
                    else:
                        l, h = acc.split_on(bc + 1)
                        new_accs.append(l)

                    if mapped.start > bc:
                        new_accs.append(mapped)
                    elif mapped.end - 1 <= bc:
                        pass
                    else:
                        l, h = mapped.split_on(bc + 1)
                        new_accs.append(h)
                elif c == "<":
                    if acc.start >= bc:
                        new_accs.append(acc)
                        pass
                    elif acc.end - 1 < bc:
                        pass
                    else:
                        l, h = acc.split_on(bc)
                        new_accs.append(h)

                    if mapped.end - 1 < bc:
                        new_accs.append(mapped)
                    elif mapped.start >= bc:
                        pass
                    else:
                        l, h = mapped.split_on(bc)
                        new_accs.append(l)
        else:
            for acc in accs:
                a, o, b = line.split()
                new_accs.append(map_range(acc, a, o, b))

        new_accs = Range.reduce_ranges(new_accs)
        accs = new_accs

    return sum(len(acc) for acc in accs)


# @profile
def map_range(acc: Range, a: str, o: str, b) -> Range:
    if o == "+":
        if a == "acc":
            a = acc.start, acc.end
            b = int(b), int(b)
        else:
            b = int(a), int(a)
            a = acc.start, acc.end
        return Range(a[0] - b[0], (a[1] - 1) - b[1], inclusive=True)
    else:
        b = int(a), int(a)
        a = acc.start, acc.end
        return Range(b[1] - (a[1] - 1), b[0] - a[0], inclusive=True)


def parse(data: str):
    lines = util.as_lines(data)
    return lines


def main():
    data: str = util.get(11, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
