from collections import Counter

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE_1 = """obbvb"""
EXAMPLE_2 = """rybryb"""

ORDER = 'roygbv'
WAYPOINT_TO_INDEX = {c: i for i, c in enumerate(ORDER)}


def waypoint_distance(a: str, b: str) -> int:
    if a == b:
        return len(ORDER)
    current_index = WAYPOINT_TO_INDEX[a]
    target_index = WAYPOINT_TO_INDEX[b]
    distance = (target_index - current_index) % len(ORDER)
    return distance


def part1(input_data: str) -> int:
    distance = 0
    current = 'r'
    for c in input_data:
        distance += waypoint_distance(current, c)
        current = c
    return distance


def part2(input_data: str) -> int:
    max_distance = 0

    # Simplify input by accounting for the duplicate waypoints
    counts = Counter(input_data)
    for waypoint, count in counts.items():
        if waypoint == 'r':
            max_distance += len(ORDER) * count
        else:
            max_distance += len(ORDER) * (count - 1)

    # Max distance for getting to each waypoint once
    simplified = sorted(set(input_data) - {'r'}, key=lambda w: WAYPOINT_TO_INDEX[w], reverse=True)
    max_distance += part1(''.join(simplified))

    return max_distance


if __name__ == '__main__':
    DAY = 2

    assert part1(EXAMPLE_1) == 16
    assert part1('roygbv') == 11
    assert part1('vbgyor') == 30
    assert part1('vvvvvv') == 35
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE_2) == 32
    assert part2('vrvbvg') == 33
    assert part2('groovyyoyo') == 55
    assert part2('roygbvroygbvroygbv') == 103
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
