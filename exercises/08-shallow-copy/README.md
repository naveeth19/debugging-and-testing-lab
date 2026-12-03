# 08. Shallow copy of nested config

## Problem
Return a copy of settings with one nested limit changed.

## Buggy implementation
[buggy.py](buggy.py)
```python
def with_limit(settings, limit):
    updated = settings.copy()
    updated["api"]["limit"] = limit
    return updated
```

## Failing test
```bash
pytest exercises/08-shallow-copy --impl buggy
```

## Root cause
`dict.copy` duplicates only the top level; nested dicts stay shared.

## Corrected implementation
[fixed.py](fixed.py)
```python
import copy

def with_limit(settings, limit):
    updated = copy.deepcopy(settings)
    updated["api"]["limit"] = limit
    return updated
```

## Verification
```bash
pytest exercises/08-shallow-copy
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Deep copy, or copy each level you modify.
