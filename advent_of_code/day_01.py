from collections import Counter

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """57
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


def part1(input_data: str) -> int:
    numbers = list(map(int, input_data.splitlines()))
    counts = Counter(numbers)
    top = counts.most_common(3)
    return top[0][0] * top[1][0] * top[2][0]


def part2(input_data: str) -> int:
    numbers = list(map(int, input_data.splitlines()))
    counts = Counter(numbers)
    items = counts.most_common()
    return items[-1][0] * items[-2][0] * items[-3][0]


if __name__ == '__main__':
    DAY = 1

    assert part1(EXAMPLE) == 186276
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 193050
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
