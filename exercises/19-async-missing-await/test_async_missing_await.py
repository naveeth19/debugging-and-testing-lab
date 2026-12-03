from conftest import load

impl = load(__file__)

import asyncio
import pytest

def test_all_saved_before_returning():
    saved = []

    async def save(item):
        await asyncio.sleep(0)
        saved.append(item)

    assert asyncio.run(impl.save_all([1, 2, 3], save)) == 3
    assert saved == [1, 2, 3]

def test_failure_propagates():
    async def save(item):
        raise OSError("disk full")

    with pytest.raises(OSError):
        asyncio.run(impl.save_all([1], save))
