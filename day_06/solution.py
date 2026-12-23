from collections import defaultdict


def delete_layer(adjacency: dict[str, set[str]]) -> None:
    boundary = {node for node, neighbours in adjacency.items() if len(neighbours) < 4}

    for node in boundary:
        del adjacency[node]

    for neighbours in adjacency.values():
        neighbours.difference_update(boundary)


if __name__ == '__main__':
    path = 'input.txt'

    with open(path, 'r') as f:
        data = [l.strip() for l in f.readlines()]

    adjacency = defaultdict(set)

    for entry in data:
        start_node, end_nodes = entry.split('-')
        end_nodes = end_nodes.split(',')

        for end_node in end_nodes:
            adjacency[start_node].add(end_node)
            adjacency[end_node].add(start_node)

    while len(adjacency) > 1:
        delete_layer(adjacency)

    # Part 1
    print(list(adjacency.keys())[0])