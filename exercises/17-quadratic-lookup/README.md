# 17. Hidden quadratic membership test

## Problem
Return ids present in both collections, keeping the order of the first.

## Buggy implementation
[buggy.py](buggy.py)
```python
def common(first, second):
    others = list(second)
    return [x for x in first if x in others]
```

## Failing test
```bash
pytest exercises/17-quadratic-lookup --impl buggy
```

## Root cause
`in` on a list scans it each time. The test counts equality comparisons, so it does not depend on timing.

## Corrected implementation
[fixed.py](fixed.py)
```python
def common(first, second):
    others = set(second)
    return [x for x in first if x in others]
```

## Verification
```bash
pytest exercises/17-quadratic-lookup
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Use a set for repeated membership tests.
