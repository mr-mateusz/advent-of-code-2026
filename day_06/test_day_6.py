from .solution import manhattan_dist


def test_manhattan_dist() -> None:
    assert manhattan_dist('1', '1', {'1': set()}) == 0
    assert manhattan_dist('1', '3', {'1': set('2'), '2': set('3')}) == 2
    assert manhattan_dist('1', '3', {'1': set(['2', '3']), '2': set('3')}) == 1
    assert manhattan_dist('1', '3', {'1': set('2'), '2': set()}) == None
    assert manhattan_dist('1', '1', {'1': set()}) == 0
    assert manhattan_dist('1', '1', {'1': set()}) == 0