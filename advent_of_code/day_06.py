import math
from collections import defaultdict

from util.input import get_input
from util.timer import ContextTimer

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def parse_node_to_neighbours(input_data: str) -> dict[int, set[int]]:
    node_to_neighbours = defaultdict(set)
    for line in input_data.splitlines():
        l, r = line.split('-')
        for r_ in r.split(','):
            node_to_neighbours[int(l)].add(int(r_))
            node_to_neighbours[int(r_)].add(int(l))
    return node_to_neighbours


def part1(input_data: str) -> int:
    node_to_neighbours = parse_node_to_neighbours(input_data)
    nodes = set(node_to_neighbours)
    while len(nodes) > 1:
        to_trim = set()
        for node in nodes:
            number_remaining_neighbours = len([neighbour for neighbour in node_to_neighbours[node] if neighbour in nodes])
            if number_remaining_neighbours < 4:
                to_trim.add(node)
        nodes -= to_trim
    return nodes.pop()


def part2(
    input_data: str,
    co_1: tuple[int, int] = (47, 30),
    co_2: tuple[int, int] = (29, 59),
    co_3: tuple[int, int] = (56, 35),
    target: int = 2026,
) -> str:
    node_to_neighbours = parse_node_to_neighbours(input_data)
    known_positions = {1: co_1, 2: co_2, 3: co_3}
    while True:
        # Use the current (initial 3) known positions in order to locate the target
        if co := find_position(node_to_neighbours, known_positions, target):
            return f'{co[0]},{co[1]}'
        # Locate any other node
        for new_id in set(node_to_neighbours) - set(known_positions):
            if new_co := find_position(node_to_neighbours, known_positions, new_id):
                known_positions[new_id] = new_co
                break


def explore_distances(node_to_neighbours: dict[int, set[int]], start: int) -> list[int]:
    distances = [math.inf] * (max(node_to_neighbours) + 1)
    distances[start] = 0
    to_explore = {start}
    while to_explore:
        node = to_explore.pop()
        new_distance = distances[node] + 1
        for neighbour in node_to_neighbours[node]:
            if new_distance < distances[neighbour]:
                to_explore.add(neighbour)
                distances[neighbour] = new_distance
    return distances


def coordinates_at_distance(x: int, y: int, distance: int) -> set[tuple[int, int]]:
    coordinates = set()
    for x_offset in range(distance + 1):
        y_offset = distance - x_offset
        coordinates.add((x + x_offset, y + y_offset))
        coordinates.add((x + x_offset, y - y_offset))
        coordinates.add((x - x_offset, y + y_offset))
        coordinates.add((x - x_offset, y - y_offset))
    return coordinates


def find_position(node_to_neighbours: dict[int, set[int]], known_positions: dict[int, tuple[int, int]], target: int) -> tuple[int, int] | None:
    distances = explore_distances(node_to_neighbours, target)
    possible_coordinates = None
    # Combine the constraints of being at the exact distance away of each know position
    for id_, co in known_positions.items():
        if possible_coordinates is None:
            possible_coordinates = coordinates_at_distance(*co, distances[id_])
        else:
            possible_coordinates &= coordinates_at_distance(*co, distances[id_])
    if isinstance(possible_coordinates, set) and len(possible_coordinates) == 1:
        return possible_coordinates.pop()
    return None


if __name__ == '__main__':
    DAY = 6

    assert part1(EXAMPLE) == 6
    with ContextTimer():
        print(f'Solution for part 1 is: {part1(get_input(DAY))}')

    assert part2(EXAMPLE, (11, 20), (10, 22), (12, 20), 7) == '12,22'
    with ContextTimer():
        print(f'Solution for part 2 is: {part2(get_input(DAY))}')
