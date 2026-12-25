from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int

    @classmethod
    def from_str(cls, text: str) -> Point:
        return cls(*map(int, text.split(",")))

    def add(self, other: tuple[int, int]) -> Point:
        return Point(self.x + other[0], self.y + other[1])

    def midpoint(self, other: tuple[int, int]) -> Point:
        return Point((self.x + other[0]) // 2, (self.y + other[1]) // 2)

    def __str__(self) -> str:
        return f'{self.x},{self.y}'


def get_location(point_name: str, instructions: frozendict[str, str]) -> Point:
    instruction = instructions[point_name]

    if "is at" in instruction:
        location = Point.from_str(instruction.split()[-1])
    elif "from" in instruction:
        offset = Point.from_str(instruction.split()[1])
        offset_point_name = instruction.split()[-1]
        location = get_location(offset_point_name, instructions).add(offset)
    elif "is between" in instruction:
        _, _, first_point_name, _, second_point_name = instruction.split()
        location = get_location(first_point_name, instructions).midpoint(get_location(second_point_name, instructions))
    else:
        raise ValueError(f"Unknown instruction for {point_name}: {instruction}")

    return location


if __name__ == "__main__":
    path = "input.txt"

    with open(path, "r") as f:
        instructions = [l.strip().split(maxsplit=1) for l in f.readlines()]

    instructions = frozendict({n: i for n, i in instructions})

    point_name_to_find = "SHOVEL"

    location = get_location(point_name_to_find, instructions)

    # Part 1
    print(location)

