from conftest import load

impl = load(__file__)

def test_adjacent_negatives():
    assert impl.drop_negatives([-1, -2, 3, -4, -5]) == [3]

def test_updates_in_place():
    data = [1, -1]
    impl.drop_negatives(data)
    assert data == [1]
