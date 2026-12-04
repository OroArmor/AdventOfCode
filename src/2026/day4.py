import util

test_data: str = \
    """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def task1(input):
    total = 0
    for line in input:
        for l in range(1, len(line) + 1):
            found = True
            for i in range(l):
                c = line[i]
                for j in range(i + l, len(line), l):
                    if c == "?":
                        c = line[j]
                    elif line[j] != "?" and c != line[j]:
                        found = False
                        break

                if not found:
                    break

            if found:
                total += l
                break

    return total


def task2(input):
    return task1(["".join(input)])


def parse(data: str):
    lines = util.as_lines(data)
    return lines


def main():
    data: str = util.get(4, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
