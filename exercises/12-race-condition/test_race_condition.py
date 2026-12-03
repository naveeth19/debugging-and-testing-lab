from conftest import load

impl = load(__file__)

import threading

def test_concurrent_increments():
    counter = impl.Counter()
    threads = [threading.Thread(target=counter.add) for _ in range(50)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert counter.value == 50
