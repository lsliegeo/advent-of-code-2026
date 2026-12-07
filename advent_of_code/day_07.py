import re

import z3

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def solve(input_data: str, target: str = 'SHOVEL') -> str:
    names = set()
    for line in input_data.splitlines():
        names.add(line.split(' ')[0])
        if ' from ' in line or ' and ' in line:
            names.add(line.split(' ')[-1])
        if ' and ' in line:
            l = line[: line.find(' and ')]
            names.add(l.split(' ')[-1])
    nodes = {name: (z3.Real(f'{name}_x'), z3.Real(f'{name}_y')) for name in names}

    solver = z3.Solver()
    for line in input_data.splitlines():
        if match := re.match(r'(\w+) is at (\d+),(\d+)', line):
            solver.add(nodes[match[1]][0] == match[2])
            solver.add(nodes[match[1]][1] == match[3])
        elif match := re.match(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)', line):
            solver.add(nodes[match[1]][0] == nodes[match[4]][0] + int(match[2]))
            solver.add(nodes[match[1]][1] == nodes[match[4]][1] + int(match[3]))
        elif match := re.match(r'(\w+) is between (\w+) and (\w+)', line):
            middle, left, right = match.groups()
            solver.add(nodes[middle][0] == (nodes[left][0] + nodes[right][0]) / 2)
            solver.add(nodes[middle][1] == (nodes[left][1] + nodes[right][1]) / 2)
        else:
            raise ValueError(line)

    assert solver.check() == z3.sat
    model = solver.model()
    x = model.eval(nodes[target][0], model_completion=True)
    y = model.eval(nodes[target][1], model_completion=True)
    return f'{x},{y}'


if __name__ == '__main__':
    DAY = 7

    assert solve(EXAMPLE) == '10185,13797'
    with ContextTimer():
        print(f'Solution for part 1 is: {solve(get_input(DAY))}')

    with ContextTimer():
        print(f'Solution for part 2 is: {solve(get_input(DAY), "X")}')
