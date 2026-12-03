from conftest import load

impl = load(__file__)

def test_different_offsets_same_instant():
    assert impl.seconds_between("2026-01-01T10:00:00+05:30", "2026-01-01T04:30:00+00:00") == 0

def test_same_zone():
    assert impl.seconds_between("2026-01-01T00:00:00+00:00", "2026-01-01T00:01:00+00:00") == 60
