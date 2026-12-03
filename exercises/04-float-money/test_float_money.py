from conftest import load

impl = load(__file__)

from decimal import Decimal

def test_exact_sum():
    assert impl.total(["0.10", "0.20"]) == Decimal("0.30")

def test_empty_is_zero():
    assert impl.total([]) == Decimal("0")
