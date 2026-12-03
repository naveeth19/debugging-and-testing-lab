# 14. File left open on error

## Problem
Read the first line as an integer and always close the file object.

## Buggy implementation
[buggy.py](buggy.py)
```python
def read_first_int(opener):
    handle = opener()
    value = int(handle.readline())
    handle.close()
    return value
```

## Failing test
```bash
pytest exercises/14-resource-leak --impl buggy
```

## Root cause
`close` is skipped when parsing raises.

## Corrected implementation
[fixed.py](fixed.py)
```python
def read_first_int(opener):
    with opener() as handle:
        return int(handle.readline())
```

## Verification
```bash
pytest exercises/14-resource-leak
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Use a context manager.
