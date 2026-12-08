import bisect

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """Seed: abcde
Password start: 60
Password length: 8"""


def parse_input_data(input_data: str) -> tuple[str, int, int]:
    seed, password_start, password_length = input_data.splitlines()
    return (
        seed.split(' ')[-1],
        int(password_start.split(' ')[-1]) - 1,
        int(password_length.split(' ')[-1]),
    )


def part1(input_data: str) -> str:
    seed, password_start, password_length = parse_input_data(input_data)
    return solve(seed, password_start, password_length)


def part2(input_data: str) -> str:
    seed, password_start, password_length = parse_input_data(input_data)
    password_start += 100000000000000
    return solve(seed, password_start, password_length)


def solve(seed: str, password_start: int, password_length: int) -> str:
    anchors = []
    value = len(seed)
    i = 0
    while value < password_start + password_length:
        anchors.append(value)
        i += 1
        value += i

    result = ''
    for i in range(password_start, password_start + password_length):
        result += backwards_lookup(seed, i, anchors)
    return result


def backwards_lookup(seed: str, position: int, anchors: list[int]) -> str:
    if position < len(seed):
        return seed[position]
    else:
        length = bisect.bisect_right(anchors, position) - 1
        anchor = anchors[length]
        original_start = length
        index = position - anchor
        reversed_index = length - index
        return backwards_lookup(seed, original_start + reversed_index, anchors)


if __name__ == '__main__':
    DAY = 8

    assert part1(EXAMPLE) == 'dceacbed'
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 'edebcaac'
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
