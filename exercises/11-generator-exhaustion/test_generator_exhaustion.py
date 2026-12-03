from conftest import load

impl = load(__file__)

def test_generator_input():
    assert impl.bounds(x for x in [3, 1, 2]) == (1, 3)

def test_list_input():
    assert impl.bounds([5]) == (5, 5)
