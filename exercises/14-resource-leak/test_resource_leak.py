from conftest import load

impl = load(__file__)

import io
import pytest

def test_closed_after_parse_error():
    handle = io.StringIO("oops")
    with pytest.raises(ValueError):
        impl.read_first_int(lambda: handle)
    assert handle.closed

def test_reads_value():
    assert impl.read_first_int(lambda: io.StringIO("7\n")) == 7
