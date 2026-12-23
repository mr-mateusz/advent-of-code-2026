import itertools
from collections import deque
from typing import Callable, Sequence


def append(_input: int, value: int) -> int:
    if _input == 0:
        return value
    return int(str(_input) + str(value))


def multiply(_input: int, value: int) -> int:
    return _input * value


def divide(_input: int, value: int) -> int:
    return _input // value


def replace(_input: int, _from: int, _to: int) -> int:
    return int(str(_input).replace(str(_from), str(_to)))


def octal(_input: int) -> int:
    return int(oct(_input)[2:])


def bksp(_input: int) -> int:
    return _input // 10


def apply_operation(_input: int, operation: str) -> int:
    if not (operation.startswith('[') and operation.endswith(']')):
        raise ValueError(f'Invalid operation: {operation}')

    op = operation[1:-1]

    if op.startswith('*'):
        return multiply(_input, int(op[1:]))
    if op.startswith('/'):
        return divide(_input, int(op[1:]))
    if '->' in op:
        source, target = map(int, op.split('->'))
        return replace(_input, source, target)
    if op == 'oct':
        return octal(_input)
    if op == 'bksp':
        return bksp(_input)

    return append(_input, int(op))


def press_buttons(current_val: int, to_press: tuple[str, ...]) -> int:
    if not to_press:
        return current_val

    next_val = apply_operation(current_val, to_press[0])

    return press_buttons(next_val, to_press[1:])


def with_limit(func: Callable[[int, str], int], _input: int, operation: str) -> int:
    result = func(_input, operation)
    if result > 9999:
        return _input
    return result


def find_possible_values(init_value: int, buttons: Sequence[str]) -> set[int]:
    possible_states = deque()
    possible_states.append(init_value)
    possible_values = {init_value}

    while possible_states:
        current_state = possible_states.popleft()

        for b in buttons:
            next_state = with_limit(apply_operation, current_state, b)

            if next_state not in possible_values:
                possible_states.append(next_state)
                possible_values.add(next_state)

    return possible_values


if __name__ == '__main__':
    path = 'input.txt'

    with open(path, 'r') as f:
        operations = f.read().strip().split()

    init_value = 0

    captured_results = set()
    for press_count in range(1, 4):
        for buttons_sequence in itertools.product(operations, repeat=press_count):
            captured_results.add(press_buttons(init_value, buttons_sequence))

    # Part 1
    print(sum(captured_results))

    # Part 2
    print(sum(find_possible_values(init_value, operations)))
