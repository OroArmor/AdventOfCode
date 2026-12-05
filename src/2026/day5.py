import util

test_data: str = \
    """[9] [*9] [/2] [1->9] [oct] [bksp]"""


def task1(input):
    to_do = [(0, 0)]

    seen = set()

    while to_do:
        v, s = to_do.pop()

        for b in input:
            v2 = b(v)
            if v2 > 9999:
                continue

            if (v2, s) not in seen:
                seen.add((v2, s))
                if s + 1 < 3:
                    to_do.append((v2, s + 1))

    return sum(set(v for v, _ in seen))


def task2(input):
    to_do = [0]

    seen = set()

    while to_do:
        v = to_do.pop()

        for b in input:
            v2 = b(v)
            if v2 > 9999:
                continue

            if v2 not in seen:
                seen.add(v2)
                to_do.append(v2)

    return sum(seen)


def parse(data: str):
    raw_buttons = data[1:-1].split("] [")
    buttons = []
    for raw in raw_buttons:
        if raw == "oct":
            buttons.append(lambda value: int(oct(value)[2:]))
        elif raw == "bksp":
            buttons.append(lambda value: value // 10)
        elif "->" in raw:
            def replace(a, b):
                buttons.append(lambda value: int(str(value).replace(a, b)))

            replace(*raw.split("->"))
        elif raw.startswith("*"):
            def mult(m):
                buttons.append(lambda value: value * m)

            mult(int(raw[1:]))
        elif raw.startswith("/"):
            def div(d):
                buttons.append(lambda value: value // d)

            div(int(raw[1:]))
        else:
            def insert(o):
                buttons.append(lambda value: value * 10 + o)

            insert(int(raw))
    return buttons


def main():
    data: str = util.get(5, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
