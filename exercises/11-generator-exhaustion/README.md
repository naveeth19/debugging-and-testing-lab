# 11. Iterator consumed twice

## Problem
Return (minimum, maximum) of any iterable.

## Buggy implementation
[buggy.py](buggy.py)
```python
def bounds(values):
    return min(values), max(values)
```

## Failing test
```bash
pytest exercises/11-generator-exhaustion --impl buggy
```

## Root cause
The first pass exhausts a generator, leaving nothing for the second.

## Corrected implementation
[fixed.py](fixed.py)
```python
def bounds(values):
    data = list(values)
    return min(data), max(data)
```

## Verification
```bash
pytest exercises/11-generator-exhaustion
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Materialise once, or compute in a single pass.
