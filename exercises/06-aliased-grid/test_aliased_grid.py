from conftest import load

impl = load(__file__)

def test_rows_are_independent():
    grid = impl.make_grid(2, 2)
    grid[0][0] = 1
    assert grid == [[1, 0], [0, 0]]

def test_no_rows():
    assert impl.make_grid(0, 3) == []
