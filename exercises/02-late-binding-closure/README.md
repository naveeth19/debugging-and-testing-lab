# 02. Closures capture variables

## Problem
`multipliers(n)` returns n functions, where function i multiplies by i.

## Buggy implementation
[buggy.py](buggy.py)
```python
def multipliers(n):
    return [lambda x: x * i for i in range(n)]
```

## Failing test
```bash
pytest exercises/02-late-binding-closure --impl buggy
```

## Root cause
Each lambda looks up `i` when called, after the loop has finished.

## Corrected implementation
[fixed.py](fixed.py)
```python
def multipliers(n):
    return [lambda x, factor=i: x * factor for i in range(n)]
```

## Verification
```bash
pytest exercises/02-late-binding-closure
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Bind loop values as default arguments or use a factory.
