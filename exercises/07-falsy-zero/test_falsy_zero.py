from conftest import load

impl = load(__file__)

def test_zero_is_respected():
    assert impl.retries({"retries": 0}) == 0

def test_unset_uses_default():
    assert impl.retries({}) == 3
