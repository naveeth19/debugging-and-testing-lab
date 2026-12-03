from conftest import load

impl = load(__file__)

def test_very_deep_chain():
    node = None
    for _ in range(20_000):
        node = {"next": node}
    assert impl.depth(node) == 20_000

def test_empty():
    assert impl.depth(None) == 0
