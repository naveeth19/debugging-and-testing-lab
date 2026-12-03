from conftest import load

impl = load(__file__)

def test_double_digit_component():
    assert impl.sort_versions(["1.10.0", "1.9.0"]) == ["1.9.0", "1.10.0"]

def test_major_version():
    assert impl.sort_versions(["10.0", "2.0"]) == ["2.0", "10.0"]
