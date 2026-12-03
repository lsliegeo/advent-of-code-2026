from util.input import get_input
from util.timer import ContextTimer

EXAMPLE_1 = """#.#.#
.....
#.#.#
.....
#.#.#"""

EXAMPLE_2 = """#.###
.##.#
##.##
.#.#.
.##.#"""


def part1(input_data: str) -> int:
    return count_formation(input_data, False)


def part2(input_data: str) -> int:
    return count_formation(input_data, True)


def count_formation(input_data: str, allow_rotations: bool) -> int:
    trees = {(x, y) for x, line in enumerate(input_data.splitlines()) for y, c in enumerate(line) if c == '#'}
    number_rotated_formations = 0
    for tree in trees:
        for next_tree in trees:
            if tree != next_tree:
                if is_formation(trees, *tree, *next_tree, allow_rotations):
                    number_rotated_formations += 1
    return number_rotated_formations // 4


def is_formation(trees: set[tuple[int, int]], x1: int, y1: int, x2: int, y2: int, allow_rotations: bool) -> bool:
    x_offset = x2 - x1
    y_offset = y2 - y1
    if x_offset and y_offset and not allow_rotations:
        return False
    return (x1 + y_offset, y1 - x_offset) in trees and (x2 + y_offset, y2 - x_offset) in trees


if __name__ == '__main__':
    DAY = 3

    assert (
        part1("""#####
#####
#####
#####
#####""")
        == 30
    )
    assert part1(EXAMPLE_1) == 5
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert (
        part2("""#######
#######
#######
#######
#######
#######
#######""")
        == 196
    )
    assert part2(EXAMPLE_2) == 5
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
