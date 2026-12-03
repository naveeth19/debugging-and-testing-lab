from conftest import load

impl = load(__file__)

def test_calls_do_not_share_state():
    assert impl.add_tag("a") == ["a"]
    assert impl.add_tag("b") == ["b"]

def test_caller_list_is_not_modified():
    original = ["x"]
    assert impl.add_tag("y", original) == ["x", "y"]
    assert original == ["x"]
