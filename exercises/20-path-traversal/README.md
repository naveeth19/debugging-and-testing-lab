# 20. Escaping the upload directory

## Problem
Resolve a file name inside base; reject anything that escapes it.

## Buggy implementation
[buggy.py](buggy.py)
```python
from pathlib import Path

def safe_path(base, name):
    return Path(base) / name
```

## Failing test
```bash
pytest exercises/20-path-traversal --impl buggy
```

## Root cause
Joining unchecked input allows `..` and absolute paths.

## Corrected implementation
[fixed.py](fixed.py)
```python
from pathlib import Path

def safe_path(base, name):
    root = Path(base).resolve()
    target = (root / name).resolve()
    if not target.is_relative_to(root):
        raise ValueError("path escapes base directory")
    return target
```

## Verification
```bash
pytest exercises/20-path-traversal
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Resolve first, then verify containment.
