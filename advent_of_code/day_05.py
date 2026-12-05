import functools
import itertools
import operator
import re
from collections.abc import Callable

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


def get_functions(input_data: str) -> list[Callable[[int], int]]:
    functions = []
    for part in input_data.split():
        if match := re.match(r'\[(\d)\]', part):
            f = functools.partial(lambda r, l: l * 10 + r, int(match.group(1)))
        elif match := re.match(r'\[\*(\d)\]', part):
            f = functools.partial(operator.mul, int(match.group(1)))
        elif match := re.match(r'\[/(\d)\]', part):
            f = functools.partial(lambda r, l: l // r, int(match.group(1)))
        elif match := re.match(r'\[(\d)->(\d)\]', part):
            f = functools.partial(lambda r1, r2, l: int(str(l).replace(r1, r2)), match.group(1), match.group(2))
        elif part == '[oct]':
            f = functools.partial(lambda l: int(oct(l)[2:]))
        elif part == '[bksp]':
            f = functools.partial(lambda l: l // 10)
        else:
            raise ValueError(f'Unexpected input: {part}')
        functions.append(f)
    return functions


def part1(input_data: str) -> int:
    functions = get_functions(input_data)
    values = {0}
    for combination in itertools.product(functions, repeat=3):
        value = 0
        for function in combination:
            value = function(value)
            values.add(value)
    return sum(values)


def part2(input_data: str) -> int:
    functions = get_functions(input_data)
    to_explore = {0}
    found = set()
    while to_explore:
        value = to_explore.pop()
        found.add(value)
        for function in functions:
            next_value = function(value)
            if next_value < 10000 and next_value not in found:
                to_explore.add(next_value)
    return sum(found)


if __name__ == '__main__':
    DAY = 5

    assert part1(EXAMPLE) == 4268
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE) == 35332647
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
