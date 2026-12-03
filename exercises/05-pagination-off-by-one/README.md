# 05. Wrong page window

## Problem
Return page `page` (1-based) of `items`.

## Buggy implementation
[buggy.py](buggy.py)
```python
def paginate(items, page, size):
    start = page * size
    return items[start:start + size]
```

## Failing test
```bash
pytest exercises/05-pagination-off-by-one --impl buggy
```

## Root cause
The offset treats a 1-based page number as 0-based, so page 1 skips the first window.

## Corrected implementation
[fixed.py](fixed.py)
```python
def paginate(items, page, size):
    if page < 1 or size < 1:
        raise ValueError("page and size must be positive")
    start = (page - 1) * size
    return items[start:start + size]
```

## Verification
```bash
pytest exercises/05-pagination-off-by-one
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
State the index base and test the first and last page.
