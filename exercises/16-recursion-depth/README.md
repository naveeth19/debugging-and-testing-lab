# 16. Stack overflow on deep data

## Problem
Return the depth of a linked chain of dicts: {'next': {...}}.

## Buggy implementation
[buggy.py](buggy.py)
```python
def depth(node):
    if node is None:
        return 0
    return 1 + depth(node.get("next"))
```

## Failing test
```bash
pytest exercises/16-recursion-depth --impl buggy
```

## Root cause
One stack frame per link exceeds Python's recursion limit.

## Corrected implementation
[fixed.py](fixed.py)
```python
def depth(node):
    count = 0
    while node is not None:
        count += 1
        node = node.get("next")
    return count
```

## Verification
```bash
pytest exercises/16-recursion-depth
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Use iteration when depth is controlled by data.
