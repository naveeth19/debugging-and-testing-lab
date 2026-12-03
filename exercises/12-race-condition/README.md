# 12. Lost updates

## Problem
`Counter.add` must be correct when called from many threads.

## Buggy implementation
[buggy.py](buggy.py)
```python
import time

class Counter:
    def __init__(self):
        self.value = 0

    def add(self):
        current = self.value
        time.sleep(0.001)
        self.value = current + 1
```

## Failing test
```bash
pytest exercises/12-race-condition --impl buggy
```

## Root cause
Read, pause and write are not atomic; threads overwrite each other. The sleep widens the window so the bug reproduces reliably.

## Corrected implementation
[fixed.py](fixed.py)
```python
import threading
import time

class Counter:
    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()

    def add(self):
        with self._lock:
            current = self.value
            time.sleep(0.001)
            self.value = current + 1
```

## Verification
```bash
pytest exercises/12-race-condition
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Guard read-modify-write with a lock.
