# 18. Versions sorted as text

## Problem
Sort version strings such as '1.10.0' numerically.

## Buggy implementation
[buggy.py](buggy.py)
```python
def sort_versions(versions):
    return sorted(versions)
```

## Failing test
```bash
pytest exercises/18-string-sorting --impl buggy
```

## Root cause
Text comparison puts '10' before '9'.

## Corrected implementation
[fixed.py](fixed.py)
```python
def sort_versions(versions):
    return sorted(versions, key=lambda v: tuple(int(p) for p in v.split(".")))
```

## Verification
```bash
pytest exercises/18-string-sorting
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Compare parsed values, not their text.
