# 09. Time zone ignored

## Problem
Return the number of seconds between two ISO-8601 timestamps with offsets.

## Buggy implementation
[buggy.py](buggy.py)
```python
from datetime import datetime

def seconds_between(start, end):
    a = datetime.fromisoformat(start).replace(tzinfo=None)
    b = datetime.fromisoformat(end).replace(tzinfo=None)
    return (b - a).total_seconds()
```

## Failing test
```bash
pytest exercises/09-naive-datetime --impl buggy
```

## Root cause
Dropping the offset compares local wall-clock readings from different zones.

## Corrected implementation
[fixed.py](fixed.py)
```python
from datetime import datetime

def seconds_between(start, end):
    a, b = datetime.fromisoformat(start), datetime.fromisoformat(end)
    return (b - a).total_seconds()
```

## Verification
```bash
pytest exercises/09-naive-datetime
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Keep timestamps timezone-aware.
