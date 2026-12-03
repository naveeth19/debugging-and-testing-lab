# 10. Errors hidden as success

## Problem
Load an integer setting; invalid text must raise ValueError.

## Buggy implementation
[buggy.py](buggy.py)
```python
def load_int(text):
    try:
        return int(text)
    except Exception:
        return 0
```

## Failing test
```bash
pytest exercises/10-swallowed-exception --impl buggy
```

## Root cause
A broad except turns corrupt input into a plausible value.

## Corrected implementation
[fixed.py](fixed.py)
```python
def load_int(text):
    return int(text)
```

## Verification
```bash
pytest exercises/10-swallowed-exception
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Catch only what you can handle.
