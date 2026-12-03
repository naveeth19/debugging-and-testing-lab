from conftest import load

impl = load(__file__)

class Id:
    comparisons = 0

    def __init__(self, n):
        self.n = n

    def __eq__(self, other):
        Id.comparisons += 1
        return self.n == other.n

    def __hash__(self):
        return self.n

def test_comparisons_grow_linearly():
    Id.comparisons = 0
    result = impl.common([Id(i) for i in range(500)], [Id(i) for i in range(500)])
    assert len(result) == 500
    assert Id.comparisons <= 1000

def test_order_preserved():
    assert impl.common([3, 1, 2], [2, 3]) == [3, 2]
