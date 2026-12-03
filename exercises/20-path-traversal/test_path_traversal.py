from conftest import load

impl = load(__file__)

import pytest

@pytest.mark.parametrize("name", ["../secret", "/etc/passwd", "a/../../b"])
def test_escape_rejected(tmp_path, name):
    with pytest.raises(ValueError):
        impl.safe_path(tmp_path, name)

def test_normal_file(tmp_path):
    assert impl.safe_path(tmp_path, "report.txt").name == "report.txt"
