import bisect
import collections
import heapq
import itertools
import typing
from functools import *
from typing import TypeVar, Callable, Iterable, List, Tuple, Union, Any, Generator

import aocd
import numpy as np
from lib.range_util import *
from lib.point_util import *

CURRENT_YEAR: int = 2026

UP = np.array([0, 1])
DOWN = np.array([0, -1])
LEFT = np.array([-1, 0])
RIGHT = np.array([1, 0])


def get(day: int, year: int = CURRENT_YEAR):
    from datetime import datetime
    from aocd.utils import AOC_TZ
    remaining = datetime(year, 12, day, tzinfo=AOC_TZ) - datetime.now(tz=AOC_TZ)
    if 0 <= remaining.seconds <= 90:
        return aocd.get_data(year=year, day=day, block=True)
    return aocd.get_data(year=year, day=day)


def list_as_ints(ints: [str]):
    return list(map(lambda x: int(x), [i.strip() for i in ints if i.strip()]))


def as_lines(s: str) -> [str]:
    return s.split("\n")


def as_double_lines(s: str) -> [str]:
    return s.split("\n\n")


def as_csv(s: str) -> [str]:
    return list(map(str.strip, s.split(",")))


def as_lines_of_int(s: str) -> [int]:
    return list_as_ints(as_lines(s))


def as_lines_of_ints(s: str) -> [int]:
    return list(map(lambda line: as_ssv_ints(line), as_lines(s)))


def as_csv_of_ints(s: str) -> [int]:
    return list_as_ints(as_csv(s))


def as_csv_lines(s: str) -> [[str]]:
    return list(map(lambda x: x.split(","), as_lines(s)))


def as_csv_lines_of_ints(s: str) -> [[int]]:
    return list(map(lambda x: list_as_ints(x.split(",")), as_lines(s)))


def as_ssv(s: str) -> [str]:
    return s.replace("\n", " ").split()


def as_ssv_ints(s: str) -> [int]:
    return list_as_ints(s.replace("\n", " ").split())


def split_on_colon(s: str) -> [str]:
    return s.split(":")


def as_list_of_colon_split(s: [str]) -> [[str]]:
    return list(map(lambda x: split_on_colon(x), s))


def as_grid(s: str) -> ([[str]], int, int):
    grid = [list(line) for line in as_lines(s)]

    return grid, len(grid[0]), len(grid)


def adjacent_directions() -> (int, int):
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx != 0 or dy != 0:
                yield dx, dy
    return


def adjacent_points() -> Generator[Point, Any, None]:
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx != 0 or dy != 0:
                yield Point(dx, dy)
    return


def cardinal_directions() -> np.ndarray:
    return Direction.values()


def adjacent_directions_3d() -> (int, int, int):
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            for dz in range(-1, 2):
                if not (dx == 0 and dy == 0 and dz == 0):
                    yield dx, dy, dz
    return


def rotate(point: np.ndarray, degrees: float):
    rad = np.deg2rad(degrees)
    rotation: np.ndarray = np.array([[np.cos(rad), -np.sin(rad)], [np.sin(rad), np.cos(rad)]]) @ point
    return rotation.astype(point.dtype)


def gcd(a: int | List[int], b: int | None = None) -> int:
    if isinstance(a, list):
        return reduce(gcd, a, 1)
    if b is None:
        raise ValueError('b must be set for non-lists!')

    while b:
        a, b = b, a % b
    return a


def lcm(a: int | Iterable[int], b: int | None = None) -> int:
    if isinstance(a, Iterable):
        return reduce(lcm, a, 1)
    if b is None:
        raise ValueError('b must be set for non-lists!')

    return a * (b // gcd(a, b))


def inv_modulo(value: int, modulo: int) -> int:
    modulo0 = modulo
    x0, x1 = 0, 1

    if modulo == 1:
        return 0

    while value > 1:
        quotient = value // modulo
        value, modulo = modulo, value % modulo
        x0, x1 = x1 - quotient * x0, x0

    if x1 < 0:
        x1 += modulo0

    return x1


def chinese_remainder_theorem(divisors: [int], remainders: [int]) -> int:
    product = reduce(int.__mul__, divisors, 1)
    return sum((product // divisor * inv_modulo(product // divisor, divisor) * remainder for divisor, remainder in zip(divisors, remainders))) % product


class HashableDict(dict):
    def __hash__(self) -> int:
        return id(self)


T = TypeVar("T")


def binary_search(list: List[T], val: T) -> (bool, int):
    """
    :param val:
    :param list:
    :return: true if found, and the index it was found or where to insert it
    """
    i = bisect.bisect_left(list, val)
    if i != len(list) and list[i] == val:
        return True, i
    return False, i


def dijkstra(start: T, neighbors: Callable[[T], Iterable[Tuple[T, float]]], is_goal: Callable[[T], bool]):
    to_test = [(0., start)]
    came_from = collections.defaultdict(set)
    distances = {start: 0.}
    ends = set()

    min_score = None

    while to_test:
        score, current = heapq.heappop(to_test)

        if is_goal(current):
            if min_score is None or score == min_score:
                min_score = score
                ends.add(current)
                continue
            else:
                came_from[current] = set()
                break

        for neighbor, cost in neighbors(current):
            distance = score + cost
            if neighbor not in distances or distance < distances[neighbor]:
                came_from[neighbor] = {current}
                distances[neighbor] = distance
                heapq.heappush(to_test, (distance, neighbor))
            elif distance <= distances[neighbor]:
                came_from[neighbor].add(current)

    return came_from, ends, min_score


def astar(
        start: T,
        neighbors: Callable[[T], Iterable[Tuple[T, float]]],
        is_goal: Callable[[T], bool],
        heuristic: Callable[[T], float],
):
    to_test = [(heuristic(start), 0., start)]
    came_from = collections.defaultdict(set)
    distances = {start: 0.}
    ends = set()

    min_score = None

    while to_test:
        estimate, score, current = heapq.heappop(to_test)

        if score > distances[current]:
            continue

        if min_score is not None and estimate > min_score:
            break

        if is_goal(current):
            if min_score is None:
                min_score = score

            if score == min_score:
                ends.add(current)
            continue

        for neighbor, cost in neighbors(current):
            distance = score + cost

            if neighbor not in distances or distance < distances[neighbor]:
                distances[neighbor] = distance
                came_from[neighbor] = {current}

                heapq.heappush(
                    to_test,
                    (distance + heuristic(neighbor), distance, neighbor)
                )

            elif distance == distances[neighbor]:
                came_from[neighbor].add(current)

    return came_from, ends, min_score


def area(points: List[Tuple[int, int]], include_boundary: bool) -> int:
    total = 0
    for a, b in itertools.pairwise(points):
        total += a[0] * b[1] - b[0] * a[1]
        if include_boundary:
            total += abs(a[0] - b[0]) + abs(a[1] - b[1])

    return total // 2 + 1


def linear_system_of_equations(a: float, b: float, c: float, d: float, e: float, f: float) -> Union[None, Tuple[float, float]]:
    """
    Solves:
        ax + by = c

        dx + ey = f
    :return: None if the two lines are parallel, including overlapping
    """

    div = (a * e - b * d)
    if div == 0:
        return None

    x = (-b * f + c * e) / div
    y = (a * f - c * d) / div
    return x, y
