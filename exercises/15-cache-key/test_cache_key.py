from conftest import load

impl = load(__file__)

def test_currencies_are_cached_separately():
    converter = impl.Converter()
    assert converter.convert(2, "USD") == 2
    assert converter.convert(2, "INR") == 160
