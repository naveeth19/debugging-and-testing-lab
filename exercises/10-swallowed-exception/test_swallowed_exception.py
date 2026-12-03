from conftest import load

impl = load(__file__)

import pytest

def test_invalid_raises():
    with pytest.raises(ValueError):
        impl.load_int("ten")

def test_valid():
    assert impl.load_int("10") == 10
