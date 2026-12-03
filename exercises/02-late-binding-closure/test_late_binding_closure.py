from conftest import load

impl = load(__file__)

def test_each_function_keeps_its_factor():
    assert [f(10) for f in impl.multipliers(3)] == [0, 10, 20]

def test_zero_functions():
    assert impl.multipliers(0) == []
