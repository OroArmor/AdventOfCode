import util
from util import *

test_data: str = \
    """...#..
......
F...F.
L..7..
......
...#.."""


# test_data: str = \
#     """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# .........."""

def print_grid(grid: dict, w, h):
    for y in range(h):
        for x in range(w):
            print(grid[Point(x, y)], end="")
        print()
    print()


def update_position(grid: dict, p: Point) -> bool:
    if grid[p] == ".":
        connects = {
            Direction.LEFT: p + Direction.LEFT in grid and (grid[p + Direction.LEFT] in "F-L"),
            Direction.RIGHT: p + Direction.RIGHT in grid and (grid[p + Direction.RIGHT] in "7-J"),
            Direction.DOWN: p + Direction.DOWN in grid and (grid[p + Direction.DOWN] in "F|7"),
            Direction.UP: p + Direction.UP in grid and (grid[p + Direction.UP] in "L|J"),
        }
        not_connects = {
            Direction.LEFT: p + Direction.LEFT not in grid or (grid[p + Direction.LEFT] in "7|J#"),
            Direction.RIGHT: p + Direction.RIGHT not in grid or (grid[p + Direction.RIGHT] in "F|L#"),
            Direction.DOWN: p + Direction.DOWN not in grid or (grid[p + Direction.DOWN] in "L-J#"),
            Direction.UP: p + Direction.UP not in grid or (grid[p + Direction.UP] in "F-7#"),
        }

        if connects[Direction.LEFT] and connects[Direction.RIGHT] or not_connects[Direction.UP] and not_connects[Direction.DOWN]:
            grid[p] = "-"
            return True
        elif connects[Direction.DOWN] and connects[Direction.UP] or not_connects[Direction.LEFT] and not_connects[Direction.RIGHT]:
            grid[p] = "|"
            return True
        elif connects[Direction.RIGHT] and connects[Direction.DOWN] or not_connects[Direction.LEFT] and not_connects[Direction.UP]:
            grid[p] = "L"
            return True
        elif connects[Direction.LEFT] and connects[Direction.DOWN] or not_connects[Direction.RIGHT] and not_connects[Direction.UP]:
            grid[p] = "J"
            return True
        elif connects[Direction.RIGHT] and connects[Direction.UP] or not_connects[Direction.LEFT] and not_connects[Direction.DOWN]:
            grid[p] = "F"
            return True
        elif connects[Direction.LEFT] and connects[Direction.UP] or not_connects[Direction.RIGHT] and not_connects[Direction.DOWN]:
            grid[p] = "7"
            return True
    return False


def task1(input):
    w, h, grid = input

    to_update = {p for p, c in grid.items() if c == "."}

    changed = True
    while changed:
        changed = False

        updated = set()
        for p in to_update:
            if update_position(grid, p):
                updated.add(p)
                changed = True

        to_update.difference_update(updated)

    points = {
        ".": 0,
        "#": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return sum(points[c] * (1 + p.x * 1000 + p.y) for p, c in grid.items())


def task2(input):
    w, h, grid = input

    DIRECTIONS = {
        "|": [Direction.UP, Direction.DOWN],
        "-": [Direction.LEFT, Direction.RIGHT],
        "F": [Direction.UP, Direction.RIGHT],
        "7": [Direction.UP, Direction.LEFT],
        "L": [Direction.DOWN, Direction.RIGHT],
        "J": [Direction.DOWN, Direction.LEFT],
    }

    changed = True
    while changed:
        changed = False

        seen = set()
        for p in grid.keys():
            if p in seen or grid[p] in ".#":
                continue

            path = {p}
            to_add = [p]
            ends = set()

            while to_add:
                a = to_add.pop()

                if grid[a] == ".":
                    ends.add(a)
                else:
                    for d in DIRECTIONS[grid[a]]:
                        if a + d not in path:
                            path.add(a + d)
                            to_add.append(a + d)

            seen |= path
            if len(ends) == 2:
                a, b = ends
                if a.manhattan(b) == 1:
                    grid[b] = "#"
                    if update_position(grid, a):
                        changed = True
                        grid[b] = "."
                        changed |= update_position(grid, b)
                    else:
                        grid[b] = "."
                        grid[a] = "#"
                        changed |= update_position(grid, b)
                        grid[a] = "."
                        changed |= update_position(grid, a)

        task1(input)

    points = {
        ".": 0,
        "#": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return sum(points[c] * (1 + p.x * 1000 + p.y) for p, c in grid.items())


def parse(data: str):
    lines = util.as_lines(data)

    h, w = len(lines), len(lines[0])

    grid = {}
    for y in range(h):
        for x in range(w):
            grid[Point(x, y)] = lines[y][x]

    return w, h, grid


def main():
    data: str = util.get(9, 2026)
    # data = test_data
    input = parse(data)
    print(input)
    print(task1(input))
    print(task2(input))


if __name__ == "__main__":
    main()
