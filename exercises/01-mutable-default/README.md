# 01. Shared default list

## Problem
`add_tag(tag)` should return a new list holding the tag when no list is given.

## Buggy implementation
[buggy.py](buggy.py)
```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
```

## Failing test
```bash
pytest exercises/01-mutable-default --impl buggy
```

## Root cause
The default list is created once, when the function is defined, and reused by every call.

## Corrected implementation
[fixed.py](fixed.py)
```python
def add_tag(tag, tags=None):
    tags = [] if tags is None else list(tags)
    tags.append(tag)
    return tags
```

## Verification
```bash
pytest exercises/01-mutable-default
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Use `None` as the sentinel for mutable defaults.
