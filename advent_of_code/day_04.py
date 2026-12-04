from util.input import get_input
from util.timer import ContextTimer

EXAMPLE_1 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

EXAMPLE_2 = """rro??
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


def barcode_min_length(barcode: str) -> int:
    for barcode_length in range(1, len(barcode) + 1):
        if all(len({barcode[i] for i in range(barcode_index, len(barcode), barcode_length)} - {'?'}) <= 1 for barcode_index in range(len(barcode) + 1)):
            return barcode_length
    raise RuntimeError


def part1(input_data: str) -> int:
    barcodes = input_data.splitlines()
    return sum(barcode_min_length(barcode) for barcode in barcodes)


def part2(input_data: str) -> int:
    barcode = ''.join(input_data.splitlines())
    return barcode_min_length(barcode)


if __name__ == '__main__':
    DAY = 4

    assert part1(EXAMPLE_1) == 16
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE_2) == 16
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
