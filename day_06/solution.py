import copy
import itertools
import math
from collections import defaultdict, deque

type Point = tuple[int, int]
type AdjacencyDict = dict[str, set[str]]


def delete_layer(adjacency: AdjacencyDict) -> None:
    boundary = {node for node, neighbours in adjacency.items() if len(neighbours) < 4}

    for node in boundary:
        del adjacency[node]

    for neighbours in adjacency.values():
        neighbours.difference_update(boundary)


def manhattan_dist(start: str, end: str, adjacency: AdjacencyDict) -> int | None:
    visited = {start}
    to_check = deque([(start, 0)])

    while to_check:
        current_node, current_dist = to_check.popleft()
        if current_node == end:
            return current_dist

        for next_node in adjacency[current_node]:
            if next_node not in visited:
                visited.add(next_node)
                to_check.append((next_node, current_dist + 1))

    return None


def find_corners(adjacency: AdjacencyDict) -> list[str]:
    corners = []
    for node, neighbours in adjacency.items():
        if len(neighbours) == 2:
            corners.append(node)

            if len(corners) == 4:
                return corners
    raise ValueError()


def find_coords(node_id: str, top_left_node_id: str, top_right_node_id: str, adjacency: AdjacencyDict) \
        -> Point:
    d1 = manhattan_dist(top_left_node_id, node_id, adjacency)
    d2 = manhattan_dist(top_right_node_id, node_id, adjacency)

    if d1 is None or d2 is None:
        raise ValueError()

    grid_size = math.isqrt(len(adjacency)) - 1

    nx = (d1 + d2 - grid_size) / 2
    ny = d1 - nx

    return int(nx), int(ny)


def calculate_offset(local: Point, target: Point) -> Point:
    return target[0] - local[0], target[1] - local[1]


def translate(point: Point, offset: Point) -> Point:
    return point[0] + offset[0], point[1] + offset[1]


if __name__ == "__main__":
    path = "input.txt"

    with open(path, 'r') as f:
        data = [l.strip() for l in f.readlines()]

    adjacency = defaultdict(set)

    for entry in data:
        start_node, end_nodes = entry.split('-')
        end_nodes = end_nodes.split(',')

        for end_node in end_nodes:
            adjacency[start_node].add(end_node)
            adjacency[end_node].add(start_node)

    adjacency_copy = copy.deepcopy(adjacency)

    while len(adjacency_copy) > 1:
        delete_layer(adjacency_copy)

    # Part 1
    print(list(adjacency_copy.keys())[0])

    # "Task" coords
    known_coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35)
    }
    id_to_find = "2026"

    corners = find_corners(adjacency)

    for c1, c2 in itertools.permutations(corners, 2):
        node_1 = find_coords("1", c1, c2, adjacency)
        node_2 = find_coords("2", c1, c2, adjacency)

        offset = calculate_offset(node_1, known_coords["1"])

        if translate(node_2, offset) != known_coords["2"]:
            continue

        node_3 = find_coords("3", c1, c2, adjacency)

        if translate(node_3, offset) != known_coords["3"]:
            continue

        node = find_coords(id_to_find, c1, c2, adjacency)
        x, y = translate(node, offset)

        # Part 2
        print(f"{x},{y}")
        break
