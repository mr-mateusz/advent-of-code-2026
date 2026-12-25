import pytest

from .solution import apply_operation, append, multiply, divide, replace, octal, bksp, press_buttons


def test_append() -> None:
    assert append(0, 3) == 3
    assert append(3, 3) == 33
    assert append(1111, 4) == 11114


def test_multiply() -> None:
    assert multiply(0, 11) == 0
    assert multiply(123, 11) == 1353


def test_divide() -> None:
    assert divide(118, 7) == 16
    assert divide(16, 7) == 2


def test_replace() -> None:
    assert replace(101, 1, 8) == 808
    assert replace(0, 0, 8) == 8


def test_octal() -> None:
    assert octal(123) == 173
    assert octal(173) == 255


def test_bksp() -> None:
    assert bksp(26) == 2
    assert bksp(2) == 0
    assert bksp(0) == 0


def test_apply_operation() -> None:
    assert apply_operation(12, '[3]') == 123
    assert apply_operation(12, '[*2]') == 24
    assert apply_operation(12, '[/2]') == 6
    assert apply_operation(12, '[1->9]') == 92
    assert apply_operation(12, '[oct]') == 14
    assert apply_operation(12, '[bksp]') == 1


@pytest.mark.parametrize('operation', ['3', '[3', '3]', '[**2]', '[2*]', '[bskp]'])
def test_invalid_operation(operation: str) -> None:
    with pytest.raises(ValueError):
        apply_operation(12, operation)


def test_press_buttons() -> None:
    assert press_buttons(42, ()) == 42
    assert press_buttons(0, ('[5]',)) == 5
    assert press_buttons(0, ('[4]', '[*2]', '[3]')) == 83
    assert press_buttons(12, ('[bksp]', '[5]')) == 15
    assert press_buttons(3, ('[*2]', '[4]')) == 64
