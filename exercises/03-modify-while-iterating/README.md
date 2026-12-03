# 03. Skipped elements

## Problem
Remove every negative number from a list in place.

## Buggy implementation
[buggy.py](buggy.py)
```python
def drop_negatives(values):
    for v in values:
        if v < 0:
            values.remove(v)
    return values
```

## Failing test
```bash
pytest exercises/03-modify-while-iterating --impl buggy
```

## Root cause
Removing during iteration shifts later items left, so the iterator skips one.

## Corrected implementation
[fixed.py](fixed.py)
```python
def drop_negatives(values):
    values[:] = [v for v in values if v >= 0]
    return values
```

## Verification
```bash
pytest exercises/03-modify-while-iterating
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Build the result, then assign to a slice.
