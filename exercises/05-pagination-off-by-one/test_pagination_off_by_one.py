from conftest import load

impl = load(__file__)

import pytest

def test_first_page():
    assert impl.paginate([1, 2, 3, 4, 5], 1, 2) == [1, 2]

def test_last_partial_page():
    assert impl.paginate([1, 2, 3, 4, 5], 3, 2) == [5]

def test_page_zero_rejected():
    with pytest.raises(ValueError):
        impl.paginate([1], 0, 2)
