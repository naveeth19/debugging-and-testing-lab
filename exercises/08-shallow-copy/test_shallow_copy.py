from conftest import load

impl = load(__file__)

def test_original_unchanged():
    original = {"api": {"limit": 10}}
    assert impl.with_limit(original, 99)["api"]["limit"] == 99
    assert original["api"]["limit"] == 10
