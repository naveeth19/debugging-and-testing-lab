# 07. Zero treated as missing

## Problem
Return the configured retry count, defaulting to 3 only when unset.

## Buggy implementation
[buggy.py](buggy.py)
```python
def retries(config):
    return config.get("retries") or 3
```

## Failing test
```bash
pytest exercises/07-falsy-zero --impl buggy
```

## Root cause
`or` replaces every falsy value, including a deliberate 0.

## Corrected implementation
[fixed.py](fixed.py)
```python
def retries(config):
    value = config.get("retries")
    return 3 if value is None else value
```

## Verification
```bash
pytest exercises/07-falsy-zero
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Test for `None` explicitly.
